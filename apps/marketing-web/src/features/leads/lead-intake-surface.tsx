import { BusinessLeadForm, type BusinessLeadType } from "./business-lead-form";
import { getPublicLeadIntakeConfig } from "./lead-intake-config";

export function LeadIntakeSurface({
  leadType,
}: {
  leadType: BusinessLeadType;
}) {
  return (
    <BusinessLeadForm
      config={getPublicLeadIntakeConfig()}
      leadType={leadType}
    />
  );
}
