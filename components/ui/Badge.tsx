"use client";

import { ReactNode } from "react";
import styles from "./Badge.module.css";

type Variant = "default" | "success" | "warning" | "accent" | "outline";

interface BadgeProps {
  children: ReactNode;
  variant?: Variant;
  className?: string;
}

export function Badge({ children, variant = "default", className = "" }: BadgeProps) {
  return <span className={`${styles.badge} ${styles[variant]} ${className}`}>{children}</span>;
}
