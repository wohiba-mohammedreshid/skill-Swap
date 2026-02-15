"use client";

import { useState } from "react";
import Link from "next/link";
import { Nav } from "@/components/Nav";
import { Card, CardHeader, CardTitle, CardContent } from "@/components/ui/Card";
import { Button } from "@/components/ui/Button";
import { mockTimeSlots } from "@/lib/mockData";
import styles from "./schedule.module.css";

const DAYS = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"];
const MONTH = "February 2025";

export default function SchedulePage() {
  const [selectedDate, setSelectedDate] = useState<number | null>(18);
  const [selectedSlot, setSelectedSlot] = useState<string | null>(null);
  const [mode, setMode] = useState<"Virtual" | "In-person">("Virtual");
  const [confirmed, setConfirmed] = useState(false);

  const handleConfirm = (e: React.FormEvent) => {
    e.preventDefault();
    if (selectedDate && selectedSlot) setConfirmed(true);
  };

  const calendarDays = Array.from({ length: 28 }, (_, i) => i + 1);

  return (
    <>
      <Nav />
      <main className={styles.main}>
        <div className="container">
          <header className={styles.header}>
            <h1>Schedule a Session</h1>
            <p className={styles.subtitle}>Pick a date, time, and mode</p>
          </header>

          {!confirmed ? (
            <form onSubmit={handleConfirm} className={styles.form}>
              <div className={styles.twoCol}>
                <Card padding="lg" className={styles.card}>
                  <CardHeader>
                    <CardTitle>Calendar</CardTitle>
                    <p className={styles.month}>{MONTH}</p>
                  </CardHeader>
                  <CardContent>
                    <div className={styles.weekdays}>
                      {DAYS.map((d) => (
                        <span key={d} className={styles.weekday}>{d}</span>
                      ))}
                    </div>
                    <div className={styles.calendarGrid}>
                      {calendarDays.map((day) => (
                        <button
                          key={day}
                          type="button"
                          className={`${styles.dayBtn} ${selectedDate === day ? styles.daySelected : ""}`}
                          onClick={() => setSelectedDate(day)}
                        >
                          {day}
                        </button>
                      ))}
                    </div>
                  </CardContent>
                </Card>

                <div className={styles.rightCol}>
                  <Card padding="lg">
                    <CardHeader>
                      <CardTitle>Time slot</CardTitle>
                    </CardHeader>
                    <CardContent>
                      <div className={styles.slots}>
                        {mockTimeSlots.map((slot) => (
                          <button
                            key={slot}
                            type="button"
                            className={`${styles.slotBtn} ${selectedSlot === slot ? styles.slotSelected : ""}`}
                            onClick={() => setSelectedSlot(slot)}
                          >
                            {slot}
                          </button>
                        ))}
                      </div>
                    </CardContent>
                  </Card>

                  <Card padding="lg">
                    <CardHeader>
                      <CardTitle>Mode</CardTitle>
                    </CardHeader>
                    <CardContent>
                      <div className={styles.modeGroup}>
                        <label className={styles.modeLabel}>
                          <input
                            type="radio"
                            name="mode"
                            checked={mode === "Virtual"}
                            onChange={() => setMode("Virtual")}
                          />
                          Virtual
                        </label>
                        <label className={styles.modeLabel}>
                          <input
                            type="radio"
                            name="mode"
                            checked={mode === "In-person"}
                            onChange={() => setMode("In-person")}
                          />
                          In-person
                        </label>
                      </div>
                    </CardContent>
                  </Card>

                  <Button
                    type="submit"
                    fullWidth
                    size="lg"
                    disabled={!selectedDate || !selectedSlot}
                  >
                    Confirm booking
                  </Button>
                </div>
              </div>
            </form>
          ) : (
            <Card padding="lg" className={styles.successCard}>
              <h2>Booking confirmed</h2>
              <p>
                Your session is set for <strong>Feb {selectedDate}, 2025</strong> at{" "}
                <strong>{selectedSlot}</strong> ({mode}).
              </p>
              <Link href="/dashboard">
                <Button>Back to dashboard</Button>
              </Link>
            </Card>
          )}
        </div>
      </main>
    </>
  );
}
