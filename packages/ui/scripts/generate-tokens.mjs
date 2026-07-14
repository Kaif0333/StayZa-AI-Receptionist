import { mkdir, readFile, writeFile } from "node:fs/promises";
import { dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const packageRoot = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const repositoryRoot = resolve(packageRoot, "../..");
const sourcePath = resolve(repositoryRoot, "machine/design-tokens.json");
const outputPath = resolve(packageRoot, "src/styles/tokens.css");

const themeSelectors = {
  cloudLight: ':root,\n[data-theme="cloud-light"]',
  warmHorizonSunset: '[data-theme="warm-horizon-sunset"]',
  midnightStayDark: '[data-theme="midnight-stay-dark"]',
};

function toKebabCase(value) {
  return value.replace(/[A-Z]/g, (letter) => `-${letter.toLowerCase()}`);
}

function renderTheme(selector, tokens) {
  const declarations = Object.entries(tokens)
    .map(
      ([name, value]) =>
        `  --${toKebabCase(name)}: ${String(value).toLowerCase()};`,
    )
    .join("\n");
  return `${selector} {\n${declarations}\n}`;
}

async function renderTokens() {
  const document = JSON.parse(await readFile(sourcePath, "utf8"));
  const sections = Object.entries(themeSelectors).map(
    ([themeName, selector]) => {
      const tokens = document.themes[themeName];
      if (!tokens || typeof tokens !== "object") {
        throw new Error(`Missing theme token object: ${themeName}`);
      }
      return renderTheme(selector, tokens);
    },
  );
  return `/* Generated from machine/design-tokens.json. Do not edit. */\n${sections.join(
    "\n\n",
  )}\n`;
}

const args = process.argv.slice(2);
if (args.some((argument) => argument !== "--check")) {
  throw new Error(`Unsupported argument: ${args.join(" ")}`);
}

const expected = await renderTokens();
if (args.includes("--check")) {
  let current = "";
  try {
    current = await readFile(outputPath, "utf8");
  } catch (error) {
    if (error?.code !== "ENOENT") {
      throw error;
    }
  }
  if (current !== expected) {
    console.error("Generated design tokens are not current.");
    process.exitCode = 1;
  }
} else {
  await mkdir(dirname(outputPath), { recursive: true });
  await writeFile(outputPath, expected, "utf8");
  console.log(`Generated ${outputPath}`);
}
