import type { ReactNode } from "react";
import Image from "next/image";

import { appIcon } from "@stayza/brand";
import { en } from "@stayza/i18n";
import { AuthLayout } from "@stayza/ui";

interface AuthSurfaceProps {
  children: ReactNode;
  description: string;
  footer?: ReactNode;
  title: string;
}

export function AuthSurface({
  children,
  description,
  footer,
  title,
}: AuthSurfaceProps) {
  return (
    <AuthLayout
      brand={<Image alt="" src={appIcon} priority />}
      description={description}
      eyebrow={en.auth.eyebrow}
      footer={footer}
      productName={en.auth.productName}
      reassurance={[
        en.auth.reassurance[0],
        en.auth.reassurance[1],
        en.auth.reassurance[2],
      ]}
      supportDescription={en.auth.supportDescription}
      supportTitle={en.auth.supportTitle}
      title={title}
    >
      {children}
    </AuthLayout>
  );
}
