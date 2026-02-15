"use client";

import { useRouter, usePathname } from "next/navigation";
import { useEffect, ReactNode } from "react";

const PUBLIC_PATHS = ["/", "/login", "/register", "/skills"];

export function ProtectedRoute({ children }: { children: ReactNode }) {
  const router = useRouter();
  const pathname = usePathname();
  const isPublic = PUBLIC_PATHS.some((p) => p === pathname || pathname.startsWith(p + "/"));

  useEffect(() => {
    // Mock: assume user is always logged in for demo. In production, check auth state.
    const isAuth = true;
    if (!isPublic && !isAuth) {
      router.replace("/login?redirect=" + encodeURIComponent(pathname));
    }
  }, [isPublic, pathname, router]);

  return <>{children}</>;
}
