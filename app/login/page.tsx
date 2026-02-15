"use client";

import { useState } from "react";
import Link from "next/link";
import { useRouter } from "next/navigation";
import { Nav } from "@/components/Nav";
import { Button } from "@/components/ui/Button";
import { Input } from "@/components/ui/Input";
import styles from "../auth.module.css";

export default function LoginPage() {
  const router = useRouter();
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [errors, setErrors] = useState<{ email?: string; password?: string; submit?: string }>({});
  const [loading, setLoading] = useState(false);

  const validate = () => {
    const next: typeof errors = {};
    if (!email.trim()) next.email = "Email is required";
    else if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) next.email = "Enter a valid email";
    if (!password) next.password = "Password is required";
    else if (password.length < 6) next.password = "Password must be at least 6 characters";
    setErrors(next);
    return Object.keys(next).length === 0;
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!validate()) return;
    setLoading(true);
    setErrors({});
    try {
      // Mock API call
      await new Promise((r) => setTimeout(r, 800));
      router.push("/dashboard");
    } catch {
      setErrors({ submit: "Invalid email or password. Please try again." });
    } finally {
      setLoading(false);
    }
  };

  return (
    <>
      <Nav />
      <main className={styles.wrap}>
        <div className={styles.card}>
          <h1 className={styles.title}>Log in</h1>
          <p className={styles.subtitle}>Welcome back to SkillSwap</p>

          <form onSubmit={handleSubmit} className={styles.form}>
            {errors.submit && (
              <div className={styles.errorBanner} role="alert">
                {errors.submit}
              </div>
            )}
            <Input
              type="email"
              label="Email"
              placeholder="you@example.com"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              error={errors.email}
              autoComplete="email"
            />
            <Input
              type="password"
              label="Password"
              placeholder="••••••••"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              error={errors.password}
              autoComplete="current-password"
            />
            <Button type="submit" fullWidth loading={loading}>
              Log in
            </Button>
          </form>

          <div className={styles.social}>
            <p className={styles.socialLabel}>Or continue with</p>
            <div className={styles.socialBtns}>
              <Button variant="outline" fullWidth type="button" disabled>
                Google
              </Button>
              <Button variant="outline" fullWidth type="button" disabled>
                GitHub
              </Button>
            </div>
          </div>

          <p className={styles.footer}>
            Don&apos;t have an account? <Link href="/register">Sign up</Link>
          </p>
        </div>
      </main>
    </>
  );
}
