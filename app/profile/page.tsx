"use client";

import { useState } from "react";
import Link from "next/link";
import { Nav } from "@/components/Nav";
import { Card, CardHeader, CardTitle, CardContent } from "@/components/ui/Card";
import { Button } from "@/components/ui/Button";
import { Avatar } from "@/components/ui/Avatar";
import { Badge } from "@/components/ui/Badge";
import { ReviewsSection, AverageRating } from "@/components/Reviews";
import { mockUser, mockReviews } from "@/lib/mockData";
import styles from "./profile.module.css";

export default function ProfilePage() {
  const [editMode, setEditMode] = useState(false);
  const [bio, setBio] = useState(mockUser.bio);
  const [location, setLocation] = useState(mockUser.location);

  return (
    <>
      <Nav />
      <main className={styles.main}>
        <div className="container">
          <Card padding="lg" className={styles.hero}>
            <div className={styles.heroTop}>
              <Avatar src={null} alt={mockUser.name} size="lg" />
              <div className={styles.heroInfo}>
                <h1 className={styles.name}>{mockUser.name}</h1>
                <AverageRating value={mockUser.rating} count={mockUser.reviewCount} />
                <p className={styles.location}>📍 {location}</p>
                <div className={styles.actions}>
                  <Button
                    variant={editMode ? "primary" : "outline"}
                    size="sm"
                    onClick={() => setEditMode(!editMode)}
                  >
                    {editMode ? "Save" : "Edit profile"}
                  </Button>
                  {editMode && (
                    <Button variant="ghost" size="sm" onClick={() => { setBio(mockUser.bio); setLocation(mockUser.location); setEditMode(false); }}>
                      Cancel
                    </Button>
                  )}
                </div>
              </div>
            </div>
            {editMode ? (
              <div className={styles.editForm}>
                <label>Bio</label>
                <textarea value={bio} onChange={(e) => setBio(e.target.value)} rows={3} className={styles.textarea} />
                <label>Location</label>
                <input type="text" value={location} onChange={(e) => setLocation(e.target.value)} className={styles.input} />
              </div>
            ) : (
              <p className={styles.bio}>{bio}</p>
            )}
          </Card>

          <div className={styles.twoCol}>
            <section>
              <Card padding="lg">
                <CardHeader>
                  <CardTitle>Skills I Teach</CardTitle>
                </CardHeader>
                <CardContent>
                  <ul className={styles.skillList}>
                    {mockUser.skillsTeaching.map((s, i) => (
                      <li key={i}>
                        <span className={styles.skillName}>{s.name}</span>
                        <Badge variant="accent">{s.proficiency}</Badge>
                      </li>
                    ))}
                  </ul>
                </CardContent>
              </Card>
            </section>
            <section>
              <Card padding="lg">
                <CardHeader>
                  <CardTitle>Skills I&apos;m Learning</CardTitle>
                </CardHeader>
                <CardContent>
                  <ul className={styles.skillList}>
                    {mockUser.skillsLearning.map((s, i) => (
                      <li key={i}>
                        <span className={styles.skillName}>{s.name}</span>
                        <Badge variant="outline">{s.proficiency}</Badge>
                      </li>
                    ))}
                  </ul>
                </CardContent>
              </Card>
            </section>
          </div>

          <section className={styles.availability}>
            <Card padding="lg">
              <CardHeader>
                <CardTitle>Availability (preview)</CardTitle>
              </CardHeader>
              <CardContent>
                <div className={styles.availSlots}>
                  {mockUser.availability.map((slot, i) => (
                    <Badge key={i} variant="default">{slot}</Badge>
                  ))}
                </div>
                <Link href="/schedule">
                  <Button variant="outline" size="sm">Open calendar</Button>
                </Link>
              </CardContent>
            </Card>
          </section>

          <section className={styles.reviews}>
            <ReviewsSection
              averageRating={mockUser.rating}
              reviewCount={mockUser.reviewCount}
              reviews={mockReviews}
              showForm={false}
            />
          </section>
        </div>
      </main>
    </>
  );
}
