import type { ReactNode } from "react";
import Image from "next/image";

import { appIcon } from "@stayza/brand";
import { en } from "@stayza/i18n";
import { AuthLayout } from "@stayza/ui";

export function AdminAuthSurface({
  children,
  description,
  title,
}: {
  children: ReactNode;
  description: string;
  title: string;
}) {
  return (
    <AuthLayout
      brand={<Image alt="" src={appIcon} priority />}
      description={description}
      eyebrow={en.adminAuth.eyebrow}
      productName={en.adminAuth.productName}
      reassurance={[
        en.adminAuth.reassurance[0],
        en.adminAuth.reassurance[1],
        en.adminAuth.reassurance[2],
      ]}
      supportDescription={en.adminAuth.supportDescription}
      supportTitle={en.adminAuth.supportTitle}
      title={title}
    >
      {children}
    </AuthLayout>
  );
}
