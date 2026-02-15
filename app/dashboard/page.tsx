"use client";

import Link from "next/link";
import { Nav } from "@/components/Nav";
import { Card, CardHeader, CardTitle, CardContent } from "@/components/ui/Card";
import { Button } from "@/components/ui/Button";
import { Badge } from "@/components/ui/Badge";
import {
  mockUser,
  mockSkillsTeach,
  mockSkillsLearn,
  mockUpcomingSessions,
  mockRecentMessages,
  mockNotifications,
} from "@/lib/mockData";
import styles from "./dashboard.module.css";

export default function DashboardPage() {
  return (
    <>
      <Nav />
      <main className={styles.main}>
        <div className="container">
          <header className={styles.header}>
            <h1>Welcome back, {mockUser.name.split(" ")[0]}!</h1>
            <p className={styles.subtitle}>Here&apos;s what&apos;s happening with your skills.</p>
          </header>

          <div className={styles.grid}>
            <section className={styles.section}>
              <h2 className={styles.sectionTitle}>Skills I Teach</h2>
              <div className={styles.cardGrid}>
                {mockSkillsTeach.map((s) => (
                  <Card key={s.id} padding="md" hover className={styles.miniCard}>
                    <CardTitle>{s.name}</CardTitle>
                    <CardContent>{s.sessions} sessions</CardContent>
                    <Link href="/profile">
                      <Button variant="ghost" size="sm">View</Button>
                    </Link>
                  </Card>
                ))}
              </div>
            </section>

            <section className={styles.section}>
              <h2 className={styles.sectionTitle}>Skills I Want to Learn</h2>
              <div className={styles.cardGrid}>
                {mockSkillsLearn.map((s) => (
                  <Card key={s.id} padding="md" hover className={styles.miniCard}>
                    <CardTitle>{s.name}</CardTitle>
                    <CardContent>{s.progress}</CardContent>
                    <Link href="/skills">
                      <Button variant="ghost" size="sm">Find teacher</Button>
                    </Link>
                  </Card>
                ))}
              </div>
            </section>

            <section className={styles.section}>
              <h2 className={styles.sectionTitle}>Upcoming Sessions</h2>
              <Card padding="md">
                <ul className={styles.sessionList}>
                  {mockUpcomingSessions.map((s) => (
                    <li key={s.id} className={styles.sessionItem}>
                      <div>
                        <strong>{s.title}</strong>
                        <span> with {s.with}</span>
                      </div>
                      <div className={styles.sessionMeta}>
                        <Badge variant="outline">{s.mode}</Badge>
                        <span>{s.date}</span>
                      </div>
                      <Link href="/schedule">
                        <Button variant="outline" size="sm">Details</Button>
                      </Link>
                    </li>
                  ))}
                </ul>
              </Card>
            </section>

            <section className={styles.section}>
              <h2 className={styles.sectionTitle}>Recent Messages</h2>
              <Card padding="md">
                <ul className={styles.msgList}>
                  {mockRecentMessages.map((m) => (
                    <li key={m.id} className={styles.msgItem}>
                      <Link href="/messages" className={styles.msgLink}>
                        <span className={styles.msgFrom}>{m.from}</span>
                        <span className={styles.msgPreview}>{m.preview}</span>
                        <span className={styles.msgTime}>{m.time}</span>
                        {m.unread && <span className={styles.unreadDot} />}
                      </Link>
                    </li>
                  ))}
                </ul>
                <Link href="/messages">
                  <Button variant="ghost" fullWidth>View all messages</Button>
                </Link>
              </Card>
            </section>

            <section className={styles.section}>
              <h2 className={styles.sectionTitle}>Notifications</h2>
              <Card padding="md">
                <ul className={styles.notifList}>
                  {mockNotifications.slice(0, 3).map((n) => (
                    <li key={n.id} className={n.read ? "" : styles.notifUnread}>
                      <p>{n.text}</p>
                      <span>{n.time}</span>
                    </li>
                  ))}
                </ul>
              </Card>
            </section>
          </div>
        </div>
      </main>
    </>
  );
}
