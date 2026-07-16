/*
 * StayZa Google Workspace -> Airtable contribution collector.
 *
 * Privacy boundary:
 * - Records metadata for approved company Drive and Calendar resources.
 * - Does not copy document contents, personal email bodies, screenshots,
 *   keystrokes, browsing history, webcam data, or personal Drive activity.
 * - Preferred Drive mode uses the Google Workspace Admin audit log so actors
 *   are identified by official company email.
 */

const STAYZA = {
  airtableApi: 'https://api.airtable.com/v0',
  adminReportsApi: 'https://admin.googleapis.com/admin/reports/v1',
  calendarApi: 'https://www.googleapis.com/calendar/v3',
  healthIntegrationDrive: 'Google Drive Activity Tracker',
  healthIntegrationCalendar: 'Google Calendar Meeting Tracker',
};

function installStayZaTriggers() {
  const managedFunctions = [
    'syncDriveAuditActivities',
    'syncCalendarMeetings',
    'sendFounderDailyDigest',
  ];

  ScriptApp.getProjectTriggers().forEach((trigger) => {
    if (managedFunctions.includes(trigger.getHandlerFunction())) {
      ScriptApp.deleteTrigger(trigger);
    }
  });

  ScriptApp.newTrigger('syncDriveAuditActivities').timeBased().everyHours(1).create();
  ScriptApp.newTrigger('syncCalendarMeetings').timeBased().everyHours(1).create();
  ScriptApp.newTrigger('sendFounderDailyDigest').timeBased().atHour(19).everyDays(1).create();
}

function testStayZaConfiguration() {
  const config = getConfig_();
  const result = {
    airtableConfigured: Boolean(
      config.airtableToken &&
        config.airtableBaseId &&
        config.contributionsTableId &&
        config.teamTableId
    ),
    adminDriveConfigured: Boolean(config.allowedDomain),
    calendarConfigured: config.calendarIds.length > 0,
    chatConfigured: Boolean(config.googleChatWebhookUrl),
  };
  console.log(JSON.stringify(result, null, 2));
  return result;
}

function syncDriveAuditActivities() {
  const config = getConfig_();
  requireConfig_(config, [
    'airtableToken',
    'airtableBaseId',
    'contributionsTableId',
    'teamTableId',
    'allowedDomain',
  ]);

  const properties = PropertiesService.getScriptProperties();
  const lastSync = properties.getProperty('DRIVE_LAST_SYNC') || hoursAgoIso_(24);
  let pageToken = '';
  let newestTime = lastSync;
  let created = 0;

  try {
    do {
      const query = {
        startTime: lastSync,
        maxResults: '1000',
      };
      if (pageToken) query.pageToken = pageToken;

      const url =
        `${STAYZA.adminReportsApi}/activity/users/all/applications/drive?` +
        toQueryString_(query);
      const response = googleApiGet_(url);
      const items = response.items || [];

      items.forEach((item) => {
        const actorEmail = String((item.actor || {}).email || '').toLowerCase();
        if (!isApprovedCompanyEmail_(actorEmail, config.allowedDomain)) return;

        const occurredAt = String((item.id || {}).time || new Date().toISOString());
        if (occurredAt > newestTime) newestTime = occurredAt;

        (item.events || []).forEach((event) => {
          const params = parametersToObject_(event.parameters || []);
          const documentId = firstValue_(
            params.doc_id || params.file_id || params.document_id || params.target_id
          );
          const documentTitle = firstValue_(
            params.doc_title || params.document_title || params.name || 'Company Drive item'
          );
          const eventName = String(event.name || 'drive_activity');
          const activityType = driveActivityType_(eventName);
          const externalId = [
            'google',
            'drive',
            String((item.id || {}).uniqueQualifier || occurredAt),
            eventName,
            documentId || 'unknown',
          ].join(':');

          if (airtableContributionExists_(config, externalId)) return;

          const member = findMemberByEmail_(config, actorEmail);
          const evidenceLink = documentId
            ? `https://drive.google.com/open?id=${encodeURIComponent(documentId)}`
            : '';

          const fields = cleanFields_({
            'Contribution Title': `${activityType}: ${documentTitle}`.slice(0, 240),
            'Occurred At': occurredAt,
            'Team Member': member.fullName || actorEmail,
            'Work Email': actorEmail,
            Department: member.department || 'Other',
            Source: driveSource_(params),
            'Activity Type': activityType,
            'Repository / Workspace': 'StayZa Google Workspace',
            'Branch / File': documentTitle,
            Summary: `${actorEmail} performed ${eventName.replace(/_/g, ' ')} on ${documentTitle}.`,
            'Evidence Link': evidenceLink,
            'External Event ID': externalId,
            Status: member.trackingEnabled ? 'Recorded' : 'Needs Mapping',
            'Company Resource': true,
            'Imported At': new Date().toISOString(),
            'Raw Details': JSON.stringify({ eventName, parameters: params }).slice(0, 9000),
          });

          airtableCreate_(config, config.contributionsTableId, fields);
          created += 1;
        });
      });

      pageToken = response.nextPageToken || '';
    } while (pageToken);

    properties.setProperty('DRIVE_LAST_SYNC', newestTime);
    updateHealth_(config, STAYZA.healthIntegrationDrive, true, '');
    if (created > 0) {
      postChat_(config, `StayZa recorded ${created} Google Drive contribution event(s).`);
    }
  } catch (error) {
    updateHealth_(config, STAYZA.healthIntegrationDrive, false, String(error));
    postChat_(config, `StayZa Drive tracker failed: ${String(error)}`);
    throw error;
  }
}

function syncCalendarMeetings() {
  const config = getConfig_();
  requireConfig_(config, [
    'airtableToken',
    'airtableBaseId',
    'contributionsTableId',
    'teamTableId',
  ]);
  if (config.calendarIds.length === 0) return;

  const properties = PropertiesService.getScriptProperties();
  const lastSync = properties.getProperty('CALENDAR_LAST_SYNC') || hoursAgoIso_(24);
  const now = new Date();
  let created = 0;

  try {
    config.calendarIds.forEach((calendarId) => {
      let pageToken = '';
      do {
        const query = {
          updatedMin: lastSync,
          timeMin: hoursAgoIso_(48),
          timeMax: new Date(now.getTime() + 7 * 24 * 60 * 60 * 1000).toISOString(),
          singleEvents: 'true',
          showDeleted: 'false',
          maxResults: '2500',
        };
        if (pageToken) query.pageToken = pageToken;

        const url =
          `${STAYZA.calendarApi}/calendars/${encodeURIComponent(calendarId)}/events?` +
          toQueryString_(query);
        const response = googleApiGet_(url);

        (response.items || []).forEach((event) => {
          if (event.status === 'cancelled') return;
          const organizerEmail = String(
            ((event.organizer || {}).email || (event.creator || {}).email || '')
          ).toLowerCase();
          if (
            config.allowedDomain &&
            organizerEmail &&
            !isApprovedCompanyEmail_(organizerEmail, config.allowedDomain)
          ) {
            return;
          }

          const eventUpdated = String(event.updated || new Date().toISOString());
          const externalId = `google:calendar:${calendarId}:${event.id}:${eventUpdated}`;
          if (airtableContributionExists_(config, externalId)) return;

          const member = findMemberByEmail_(config, organizerEmail);
          const start = (event.start || {}).dateTime || (event.start || {}).date || '';
          const end = (event.end || {}).dateTime || (event.end || {}).date || '';
          const attendees = (event.attendees || [])
            .map((attendee) => attendee.email)
            .filter(Boolean)
            .slice(0, 20);
          const title = String(event.summary || 'StayZa meeting');

          const fields = cleanFields_({
            'Contribution Title': `Meeting: ${title}`.slice(0, 240),
            'Occurred At': start || eventUpdated,
            'Team Member': member.fullName || organizerEmail || 'StayZa team',
            'Work Email': organizerEmail,
            Department: member.department || 'Other',
            Source: 'Google Calendar',
            'Activity Type': 'Meeting',
            'Repository / Workspace': calendarId,
            'Branch / File': title,
            Summary: `Official meeting scheduled from ${start} to ${end}. Attendees: ${attendees.join(', ')}`.slice(
              0,
              9000
            ),
            'Evidence Link': event.htmlLink || '',
            'External Event ID': externalId,
            Status: member.trackingEnabled ? 'Recorded' : 'Needs Mapping',
            'Company Resource': true,
            'Imported At': new Date().toISOString(),
          });

          airtableCreate_(config, config.contributionsTableId, fields);
          created += 1;
        });

        pageToken = response.nextPageToken || '';
      } while (pageToken);
    });

    properties.setProperty('CALENDAR_LAST_SYNC', new Date().toISOString());
    updateHealth_(config, STAYZA.healthIntegrationCalendar, true, '');
    if (created > 0) {
      postChat_(config, `StayZa recorded ${created} official Calendar meeting event(s).`);
    }
  } catch (error) {
    updateHealth_(config, STAYZA.healthIntegrationCalendar, false, String(error));
    postChat_(config, `StayZa Calendar tracker failed: ${String(error)}`);
    throw error;
  }
}

function sendFounderDailyDigest() {
  const config = getConfig_();
  requireConfig_(config, ['airtableToken', 'airtableBaseId', 'contributionsTableId']);
  if (!config.googleChatWebhookUrl) return;

  const formula = "IS_AFTER({Occurred At}, DATEADD(NOW(), -1, 'days'))";
  const records = airtableList_(config, config.contributionsTableId, {
    filterByFormula: formula,
    pageSize: '100',
  });

  const byMember = {};
  const bySource = {};
  records.forEach((record) => {
    const fields = record.fields || {};
    const member = fields['Team Member'] || 'Unmapped';
    const source = fields.Source || 'Other';
    byMember[member] = (byMember[member] || 0) + 1;
    bySource[source] = (bySource[source] || 0) + 1;
  });

  const memberLines = Object.keys(byMember)
    .sort((a, b) => byMember[b] - byMember[a])
    .slice(0, 12)
    .map((name) => `• ${name}: ${byMember[name]} evidence event(s)`);
  const sourceLines = Object.keys(bySource)
    .sort((a, b) => bySource[b] - bySource[a])
    .map((name) => `${name}: ${bySource[name]}`)
    .join(' | ');

  const message = [
    `StayZa founder digest — last 24 hours`,
    `Total tracked evidence: ${records.length}`,
    sourceLines || 'No connected activity recorded.',
    ...memberLines,
    '',
    'Counts are evidence signals, not employee rankings. Review the linked outputs in Airtable.',
  ].join('\n');
  postChat_(config, message);
}

function getConfig_() {
  const properties = PropertiesService.getScriptProperties();
  return {
    airtableToken: properties.getProperty('AIRTABLE_TOKEN') || '',
    airtableBaseId: properties.getProperty('AIRTABLE_BASE_ID') || '',
    contributionsTableId:
      properties.getProperty('AIRTABLE_CONTRIBUTIONS_TABLE_ID') || '',
    teamTableId: properties.getProperty('AIRTABLE_TEAM_TABLE_ID') || '',
    automationHealthTableId:
      properties.getProperty('AIRTABLE_AUTOMATION_HEALTH_TABLE_ID') || '',
    allowedDomain: (properties.getProperty('STAYZA_ALLOWED_DOMAIN') || '').toLowerCase(),
    calendarIds: (properties.getProperty('STAYZA_CALENDAR_IDS') || '')
      .split(',')
      .map((value) => value.trim())
      .filter(Boolean),
    googleChatWebhookUrl: properties.getProperty('GOOGLE_CHAT_WEBHOOK_URL') || '',
  };
}

function requireConfig_(config, keys) {
  const missing = keys.filter((key) => !config[key]);
  if (missing.length) {
    throw new Error(`Missing Script Properties: ${missing.join(', ')}`);
  }
}

function googleApiGet_(url) {
  const response = UrlFetchApp.fetch(url, {
    method: 'get',
    headers: {
      Authorization: `Bearer ${ScriptApp.getOAuthToken()}`,
      Accept: 'application/json',
    },
    muteHttpExceptions: true,
  });
  const status = response.getResponseCode();
  const text = response.getContentText();
  if (status < 200 || status >= 300) {
    throw new Error(`Google API ${status}: ${text.slice(0, 1000)}`);
  }
  return text ? JSON.parse(text) : {};
}

function airtableCreate_(config, tableId, fields) {
  return airtableFetch_(config, 'post', tableId, '', { fields, typecast: true });
}

function airtableContributionExists_(config, externalId) {
  const escaped = String(externalId).replace(/\\/g, '\\\\').replace(/'/g, "\\'");
  const records = airtableList_(config, config.contributionsTableId, {
    filterByFormula: `{External Event ID}='${escaped}'`,
    maxRecords: '1',
  });
  return records.length > 0;
}

function airtableList_(config, tableId, params) {
  let offset = '';
  const records = [];
  do {
    const query = Object.assign({}, params || {});
    if (offset) query.offset = offset;
    const response = airtableFetch_(config, 'get', tableId, '', null, query);
    (response.records || []).forEach((record) => records.push(record));
    offset = response.offset || '';
  } while (offset);
  return records;
}

function airtableFetch_(config, method, tableId, suffix, payload, params) {
  let url = `${STAYZA.airtableApi}/${config.airtableBaseId}/${encodeURIComponent(tableId)}${
    suffix || ''
  }`;
  if (params) url += `?${toQueryString_(params)}`;
  const options = {
    method,
    headers: {
      Authorization: `Bearer ${config.airtableToken}`,
      Accept: 'application/json',
    },
    muteHttpExceptions: true,
  };
  if (payload) {
    options.contentType = 'application/json';
    options.payload = JSON.stringify(payload);
  }
  const response = UrlFetchApp.fetch(url, options);
  const status = response.getResponseCode();
  const text = response.getContentText();
  if (status < 200 || status >= 300) {
    throw new Error(`Airtable ${status}: ${text.slice(0, 1000)}`);
  }
  return text ? JSON.parse(text) : {};
}

function findMemberByEmail_(config, email) {
  if (!email) return { fullName: '', department: 'Other', trackingEnabled: false };
  const escaped = String(email).replace(/\\/g, '\\\\').replace(/'/g, "\\'");
  const records = airtableList_(config, config.teamTableId, {
    filterByFormula: `LOWER({Work Email})='${escaped.toLowerCase()}'`,
    maxRecords: '1',
  });
  if (!records.length) {
    return { fullName: '', department: 'Other', trackingEnabled: false };
  }
  const fields = records[0].fields || {};
  return {
    fullName: fields['Full Name'] || '',
    department: fields.Department || 'Other',
    trackingEnabled: Boolean(fields['Activity Tracking Enabled']),
  };
}

function updateHealth_(config, integration, success, errorText) {
  if (!config.automationHealthTableId) return;
  const escaped = String(integration).replace(/'/g, "\\'");
  const records = airtableList_(config, config.automationHealthTableId, {
    filterByFormula: `{Integration}='${escaped}'`,
    maxRecords: '1',
  });
  if (!records.length) return;
  const fields = success
    ? {
        Enabled: true,
        Readiness: 'Ready',
        'Last Successful Sync': new Date().toISOString(),
        'Last Error': '',
      }
    : {
        Enabled: false,
        Readiness: 'Error',
        'Last Error': String(errorText || '').slice(0, 9000),
      };
  airtableFetch_(
    config,
    'patch',
    config.automationHealthTableId,
    `/${records[0].id}`,
    { fields, typecast: true }
  );
}

function postChat_(config, text) {
  if (!config.googleChatWebhookUrl) return;
  const response = UrlFetchApp.fetch(config.googleChatWebhookUrl, {
    method: 'post',
    contentType: 'application/json',
    payload: JSON.stringify({ text: String(text).slice(0, 4000) }),
    muteHttpExceptions: true,
  });
  if (response.getResponseCode() >= 300) {
    console.error(`Google Chat webhook failed: ${response.getContentText()}`);
  }
}

function driveActivityType_(eventName) {
  const normalized = String(eventName).toLowerCase();
  if (normalized.includes('create') || normalized.includes('upload')) return 'File Created';
  if (
    normalized.includes('edit') ||
    normalized.includes('rename') ||
    normalized.includes('move') ||
    normalized.includes('change')
  ) {
    return 'File Edited';
  }
  if (normalized.includes('permission') || normalized.includes('share')) return 'File Shared';
  return 'Other';
}

function driveSource_(params) {
  const title = String(firstValue_(params.doc_title || params.document_title || '')).toLowerCase();
  const mime = String(firstValue_(params.doc_type || params.mime_type || '')).toLowerCase();
  if (mime.includes('spreadsheet') || title.endsWith('.xlsx')) return 'Google Sheets';
  if (mime.includes('presentation') || title.endsWith('.pptx')) return 'Google Slides';
  if (mime.includes('document') || title.endsWith('.docx')) return 'Google Docs';
  return 'Google Drive';
}

function parametersToObject_(parameters) {
  const result = {};
  parameters.forEach((parameter) => {
    const value =
      parameter.value !== undefined
        ? parameter.value
        : parameter.intValue !== undefined
        ? parameter.intValue
        : parameter.boolValue !== undefined
        ? parameter.boolValue
        : parameter.multiValue !== undefined
        ? parameter.multiValue
        : parameter.multiIntValue !== undefined
        ? parameter.multiIntValue
        : '';
    result[parameter.name] = value;
  });
  return result;
}

function firstValue_(value) {
  return Array.isArray(value) ? value[0] : value || '';
}

function cleanFields_(fields) {
  const cleaned = {};
  Object.keys(fields).forEach((key) => {
    const value = fields[key];
    if (value !== '' && value !== null && value !== undefined) cleaned[key] = value;
  });
  return cleaned;
}

function isApprovedCompanyEmail_(email, domain) {
  if (!email || !domain) return false;
  return email.toLowerCase().endsWith(`@${domain.toLowerCase()}`);
}

function hoursAgoIso_(hours) {
  return new Date(Date.now() - hours * 60 * 60 * 1000).toISOString();
}

function toQueryString_(params) {
  return Object.keys(params)
    .map((key) => `${encodeURIComponent(key)}=${encodeURIComponent(params[key])}`)
    .join('&');
}
