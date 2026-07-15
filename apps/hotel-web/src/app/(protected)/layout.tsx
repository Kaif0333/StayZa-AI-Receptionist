import type { ReactNode } from "react";

import { WorkspaceProvider } from "../../features/workspace/workspace-provider";

export default function ProtectedLayout({ children }: { children: ReactNode }) {
  return <WorkspaceProvider>{children}</WorkspaceProvider>;
}
