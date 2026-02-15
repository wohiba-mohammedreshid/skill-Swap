"use client";

import { useState } from "react";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/Card";
import { Button } from "@/components/ui/Button";
import { mockReviews } from "@/lib/mockData";
import styles from "./Reviews.module.css";

export function StarRating({ value, onChange, readonly = false }: { value: number; onChange?: (v: number) => void; readonly?: boolean }) {
  return (
    <div className={styles.stars} role={readonly ? "img" : undefined} aria-label={readonly ? `Rating: ${value} out of 5` : undefined}>
      {[1, 2, 3, 4, 5].map((star) => (
        <button
          key={star}
          type="button"
          className={`${styles.star} ${star <= value ? styles.filled : ""}`}
          disabled={readonly}
          onClick={() => onChange?.(star)}
          aria-label={readonly ? undefined : `Rate ${star} stars`}
        >
          ★
        </button>
      ))}
    </div>
  );
}

export function ReviewsList({ reviews = mockReviews }: { reviews?: { id: string; author: string; rating: number; text: string; date: string }[] }) {
  return (
    <div className={styles.reviewList}>
      {reviews.map((r) => (
        <div key={r.id} className={styles.reviewItem}>
          <div className={styles.reviewHeader}>
            <StarRating value={r.rating} readonly />
            <span className={styles.reviewAuthor}>{r.author}</span>
            <span className={styles.reviewDate}>{r.date}</span>
          </div>
          <p className={styles.reviewText}>{r.text}</p>
        </div>
      ))}
    </div>
  );
}

export function AverageRating({ value, count }: { value: number; count: number }) {
  return (
    <div className={styles.average}>
      <span className={styles.averageValue}>{value.toFixed(1)}</span>
      <StarRating value={Math.round(value)} readonly />
      <span className={styles.averageCount}>({count} reviews)</span>
    </div>
  );
}

export function ReviewForm({ onSubmit }: { onSubmit?: (rating: number, text: string) => void }) {
  const [rating, setRating] = useState(0);
  const [text, setText] = useState("");

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    onSubmit?.(rating, text);
    setRating(0);
    setText("");
  };

  return (
    <form onSubmit={handleSubmit} className={styles.form}>
      <label className={styles.formLabel}>Your rating</label>
      <StarRating value={rating} onChange={setRating} />
      <label className={styles.formLabel}>Your review</label>
      <textarea
        className={styles.textarea}
        value={text}
        onChange={(e) => setText(e.target.value)}
        placeholder="Share your experience..."
        rows={4}
        required
      />
      <Button type="submit" disabled={rating === 0 || !text.trim()}>
        Submit Review
      </Button>
    </form>
  );
}

export function ReviewsSection({
  averageRating = 4.8,
  reviewCount = 24,
  reviews = mockReviews,
  showForm = false,
}: {
  averageRating?: number;
  reviewCount?: number;
  reviews?: { id: string; author: string; rating: number; text: string; date: string }[];
  showForm?: boolean;
}) {
  return (
    <Card padding="lg">
      <CardHeader>
        <CardTitle>Reviews</CardTitle>
        <AverageRating value={averageRating} count={reviewCount} />
      </CardHeader>
      <CardContent>
        {showForm && <ReviewForm />}
        <ReviewsList reviews={reviews} />
      </CardContent>
    </Card>
  );
}
