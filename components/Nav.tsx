"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { useTheme } from "@/components/ThemeProvider";
import { Button } from "@/components/ui/Button";
import { Avatar } from "@/components/ui/Avatar";
import { mockUser, mockNotifications } from "@/lib/mockData";
import { useState } from "react";
import styles from "./Nav.module.css";

const navLinks = [
  { href: "/", label: "Home" },
  { href: "/skills", label: "Explore Skills" },
  { href: "/dashboard", label: "Dashboard" },
  { href: "/messages", label: "Messages" },
];

export function Nav() {
  const pathname = usePathname();
  const { theme, toggleTheme } = useTheme();
  const [notifOpen, setNotifOpen] = useState(false);
  const [mobileOpen, setMobileOpen] = useState(false);
  const isAuth = true; // Mock: assume logged in when on dashboard/messages etc.

  return (
    <nav className={styles.nav}>
      <div className="container">
        <div className={styles.inner}>
          <Link href="/" className={styles.logo}>
            SkillSwap
          </Link>

          <ul className={`${styles.links} ${mobileOpen ? styles.linksOpen : ""}`}>
            {navLinks.map((link) => (
              <li key={link.href}>
                <Link
                  href={link.href}
                  className={pathname === link.href ? styles.linkActive : ""}
                  onClick={() => setMobileOpen(false)}
                >
                  {link.label}
                </Link>
              </li>
            ))}
          </ul>

          <div className={styles.actions}>
            <button
              type="button"
              className={styles.themeBtn}
              onClick={toggleTheme}
              aria-label={theme === "dark" ? "Switch to light mode" : "Switch to dark mode"}
            >
              {theme === "dark" ? "☀️" : "🌙"}
            </button>

            {isAuth ? (
              <>
                <div className={styles.notifWrap}>
                  <button
                    type="button"
                    className={styles.iconBtn}
                    onClick={() => setNotifOpen(!notifOpen)}
                    aria-label="Notifications"
                    aria-expanded={notifOpen}
                  >
                    🔔
                    {mockNotifications.some((n) => !n.read) && <span className={styles.notifDot} />}
                  </button>
                  {notifOpen && (
                    <>
                      <div className={styles.backdrop} onClick={() => setNotifOpen(false)} />
                      <div className={styles.notifDropdown}>
                        <p className={styles.notifTitle}>Notifications</p>
                        {mockNotifications.map((n) => (
                          <div key={n.id} className={`${styles.notifItem} ${!n.read ? styles.unread : ""}`}>
                            <p>{n.text}</p>
                            <span>{n.time}</span>
                          </div>
                        ))}
                      </div>
                    </>
                  )}
                </div>
                <Link href="/profile" className={styles.avatarLink} onClick={() => setMobileOpen(false)}>
                  <Avatar src={null} alt={mockUser.name} size="sm" />
                </Link>
              </>
            ) : (
              <>
                <Link href="/login">
                  <Button variant="ghost" size="sm">Log in</Button>
                </Link>
                <Link href="/register">
                  <Button size="sm">Sign Up</Button>
                </Link>
              </>
            )}

            <button
              type="button"
              className={styles.mobileToggle}
              onClick={() => setMobileOpen(!mobileOpen)}
              aria-label="Menu"
              aria-expanded={mobileOpen}
            >
              {mobileOpen ? "✕" : "☰"}
            </button>
          </div>
        </div>
      </div>
    </nav>
  );
}
