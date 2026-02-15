"use client";

import styles from "./Avatar.module.css";

type Size = "sm" | "md" | "lg";

interface AvatarProps {
  src?: string | null;
  alt: string;
  size?: Size;
  className?: string;
  showOnline?: boolean;
}

export function Avatar({ src, alt, size = "md", className = "", showOnline }: AvatarProps) {
  const initials = alt
    .split(" ")
    .map((n) => n[0])
    .join("")
    .toUpperCase()
    .slice(0, 2);

  return (
    <div className={`${styles.wrapper} ${styles[size]} ${className}`}>
      {src ? (
        // eslint-disable-next-line @next/next/no-img-element
        <img src={src} alt={alt} className={styles.img} />
      ) : (
        <span className={styles.initials}>{initials}</span>
      )}
      {showOnline != null && (
        <span
          className={`${styles.indicator} ${showOnline ? styles.online : styles.offline}`}
          aria-hidden
        />
      )}
    </div>
  );
}
