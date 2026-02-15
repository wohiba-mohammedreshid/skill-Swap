import styles from "./Skeleton.module.css";

export function Skeleton({ className = "" }: { className?: string }) {
  return <div className={`${styles.skeleton} ${className}`} aria-hidden />;
}

export function CardSkeleton() {
  return (
    <div className={styles.card}>
      <Skeleton className={styles.avatar} />
      <Skeleton className={styles.line1} />
      <Skeleton className={styles.line2} />
      <Skeleton className={styles.button} />
    </div>
  );
}
