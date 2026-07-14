import Image from "next/image";

import { logoLockup } from "@stayza/brand";
import { en } from "@stayza/i18n";
import { AppShell } from "@stayza/ui";

export default function Home() {
  return (
    <AppShell productName="StayZa Marketing" {...en.marketing}>
      <section
        aria-label="StayZa brand and theme preview"
        className="app-proof"
      >
        <Image
          alt="StayZa"
          className="app-proof__logo"
          src={logoLockup}
          priority
        />
        <a className="app-proof__link" href="/theme-preview">
          Open theme preview
        </a>
      </section>
    </AppShell>
  );
}
