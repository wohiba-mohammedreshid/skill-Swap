import Link from "next/link";
import { Nav } from "@/components/Nav";
import { Footer } from "@/components/Footer";
import { Button } from "@/components/ui/Button";
import { Card } from "@/components/ui/Card";
import styles from "./page.module.css";

export default function LandingPage() {
  return (
    <>
      <Nav />
      <main>
        {/* Hero */}
        <section className={styles.hero}>
          <div className="container">
            <div className={styles.heroContent}>
              <h1 className={styles.heroTitle}>Learn Anything. Teach What You Love.</h1>
              <p className={styles.heroSubtitle}>
                Connect with peers who share your passions. Swap skills, schedule sessions, and grow together—all in one place.
              </p>
              <div className={styles.heroCta}>
                <Link href="/register">
                  <Button size="lg">Sign Up</Button>
                </Link>
                <Link href="/skills">
                  <Button variant="outline" size="lg">
                    Explore Skills
                  </Button>
                </Link>
              </div>
            </div>
            <div className={styles.heroVisual} aria-hidden />
          </div>
        </section>

        {/* Features */}
        <section className={styles.section}>
          <div className="container">
            <h2 className={styles.sectionTitle}>Why SkillSwap?</h2>
            <div className={styles.featuresGrid}>
              <Card padding="lg" hover className={styles.featureCard}>
                <div className={styles.featureIcon}>🎯</div>
                <h3 className={styles.featureTitle}>Smart Matching</h3>
                <p className={styles.featureText}>
                  Get matched with learners and teachers based on skills, availability, and goals.
                </p>
              </Card>
              <Card padding="lg" hover className={styles.featureCard}>
                <div className={styles.featureIcon}>📅</div>
                <h3 className={styles.featureTitle}>Flexible Scheduling</h3>
                <p className={styles.featureText}>
                  Book virtual or in-person sessions at times that work for you.
                </p>
              </Card>
              <Card padding="lg" hover className={styles.featureCard}>
                <div className={styles.featureIcon}>⭐</div>
                <h3 className={styles.featureTitle}>Community Reviews</h3>
                <p className={styles.featureText}>
                  Read real reviews and ratings so you know who you&apos;re learning from.
                </p>
              </Card>
            </div>
          </div>
        </section>

        {/* Testimonials */}
        <section className={`${styles.section} ${styles.testimonials}`}>
          <div className="container">
            <h2 className={styles.sectionTitle}>What people say</h2>
            <div className={styles.testimonialGrid}>
              <Card padding="lg" className={styles.testimonialCard}>
                <p className={styles.testimonialQuote}>
                  &ldquo;I found a Spanish conversation partner in a week. So much better than generic apps!&rdquo;
                </p>
                <p className={styles.testimonialAuthor}>— Maria G., Learner</p>
              </Card>
              <Card padding="lg" className={styles.testimonialCard}>
                <p className={styles.testimonialQuote}>
                  &ldquo;Teaching guitar on the side and learning design. SkillSwap makes both easy.&rdquo;
                </p>
                <p className={styles.testimonialAuthor}>— Jake T., Teacher & Learner</p>
              </Card>
              <Card padding="lg" className={styles.testimonialCard}>
                <p className={styles.testimonialQuote}>
                  &ldquo;The scheduling and messaging are seamless. Exactly what I needed.&rdquo;
                </p>
                <p className={styles.testimonialAuthor}>— Sam L., Photographer</p>
              </Card>
            </div>
          </div>
        </section>

        {/* CTA strip */}
        <section className={styles.ctaStrip}>
          <div className="container">
            <h2 className={styles.ctaTitle}>Ready to swap skills?</h2>
            <Link href="/register">
              <Button size="lg">Get started free</Button>
            </Link>
          </div>
        </section>
      </main>
      <Footer />
    </>
  );
}
