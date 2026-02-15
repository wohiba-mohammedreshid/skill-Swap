"use client";

import { useState } from "react";
import { Nav } from "@/components/Nav";
import { Card, CardContent } from "@/components/ui/Card";
import { Button } from "@/components/ui/Button";
import { Input } from "@/components/ui/Input";
import { Avatar } from "@/components/ui/Avatar";
import { Badge } from "@/components/ui/Badge";
import { mockTeachers } from "@/lib/mockData";
import styles from "./skills.module.css";

export default function SkillSearchPage() {
  const [query, setQuery] = useState("");
  const [ratingFilter, setRatingFilter] = useState("");
  const [availabilityFilter, setAvailabilityFilter] = useState("");
  const [locationFilter, setLocationFilter] = useState("");

  const filtered = mockTeachers.filter((t) => {
    const matchQuery = !query || t.skill.toLowerCase().includes(query.toLowerCase()) || t.name.toLowerCase().includes(query.toLowerCase());
    const matchRating = !ratingFilter || t.rating >= Number(ratingFilter);
    const matchLoc = !locationFilter || t.location.toLowerCase().includes(locationFilter.toLowerCase());
    return matchQuery && matchRating && matchLoc;
  });

  return (
    <>
      <Nav />
      <main className={styles.main}>
        <div className="container">
          <header className={styles.header}>
            <h1>Explore Skills</h1>
            <p className={styles.subtitle}>Find teachers and start learning</p>
          </header>

          <div className={styles.searchBar}>
            <Input
              type="search"
              placeholder="Search by skill or name..."
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              className={styles.searchInput}
            />
          </div>

          <div className={styles.filters}>
            <select
              value={ratingFilter}
              onChange={(e) => setRatingFilter(e.target.value)}
              className={styles.select}
              aria-label="Filter by rating"
            >
              <option value="">Any rating</option>
              <option value="4">4+ stars</option>
              <option value="4.5">4.5+ stars</option>
            </select>
            <select
              value={availabilityFilter}
              onChange={(e) => setAvailabilityFilter(e.target.value)}
              className={styles.select}
              aria-label="Filter by availability"
            >
              <option value="">Any availability</option>
              <option value="weekday">Weekdays</option>
              <option value="weekend">Weekends</option>
            </select>
            <input
              type="text"
              placeholder="Location"
              value={locationFilter}
              onChange={(e) => setLocationFilter(e.target.value)}
              className={styles.locationInput}
            />
          </div>

          <div className={styles.grid}>
            {filtered.map((teacher) => (
              <Card key={teacher.id} padding="md" hover className={styles.teacherCard}>
                <div className={styles.cardTop}>
                  <Avatar src={null} alt={teacher.name} size="lg" />
                  <div>
                    <h3 className={styles.teacherName}>{teacher.name}</h3>
                    <p className={styles.teacherSkill}>{teacher.skill}</p>
                    <div className={styles.rating}>
                      ⭐ {teacher.rating}
                    </div>
                  </div>
                </div>
                <CardContent>
                  <p className={styles.bio}>{teacher.bio}</p>
                  <Badge variant="outline">{teacher.location}</Badge>
                </CardContent>
                <Button fullWidth>Request Session</Button>
              </Card>
            ))}
          </div>

          {filtered.length === 0 && (
            <div className={styles.empty}>
              <p>No teachers match your filters. Try adjusting your search.</p>
            </div>
          )}
        </div>
      </main>
    </>
  );
}
