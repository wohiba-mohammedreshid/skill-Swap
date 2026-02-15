import Link from "next/link";
import styles from "./Footer.module.css";

const links = [
  { label: "About", href: "/about" },
  { label: "Explore Skills", href: "/skills" },
  { label: "How it works", href: "/how-it-works" },
  { label: "Contact", href: "/contact" },
  { label: "Privacy", href: "/privacy" },
  { label: "Terms", href: "/terms" },
];

export function Footer() {
  return (
    <footer className={styles.footer}>
      <div className="container">
        <div className={styles.grid}>
          <div className={styles.brand}>
            <Link href="/" className={styles.logo}>
              SkillSwap
            </Link>
            <p className={styles.tagline}>Learn anything. Teach what you love.</p>
          </div>
          <div className={styles.links}>
            {links.map((link) => (
              <Link key={link.href} href={link.href}>
                {link.label}
              </Link>
            ))}
          </div>
        </div>
        <div className={styles.bottom}>
          <p>&copy; {new Date().getFullYear()} SkillSwap. All rights reserved.</p>
        </div>
      </div>
    </footer>
  );
}
