# SkillSwap – Frontend

A modern, responsive frontend for a peer-to-peer learning platform where users teach and learn skills by matching with each other.

## Stack

- **React** with **Next.js 14** (App Router)
- **CSS** (CSS Modules + global design tokens)
- **TypeScript**
- Mobile-first, responsive layout
- Dark mode support

## Getting started

```bash
npm install
npm run dev
```

Open [http://localhost:3000](http://localhost:3000).

## Scripts

- `npm run dev` – Development server
- `npm run build` – Production build
- `npm run start` – Run production build
- `npm run lint` – Run ESLint

## Pages

| Route | Description |
|-------|-------------|
| `/` | Landing – hero, features, testimonials, footer |
| `/login` | Login – email/password, validation, social UI |
| `/register` | Register – sign up form, validation |
| `/dashboard` | Dashboard – skills teach/learn, sessions, messages, notifications |
| `/profile` | Profile – bio, skills, availability, reviews, edit mode |
| `/skills` | Skill search – filters, teacher cards, “Request Session” |
| `/messages` | Messaging – conversation list, chat, typing indicator UI |
| `/schedule` | Session scheduling – calendar, time slots, Virtual/In-person, confirm |

## Features

- **Reusable UI:** Button, Card, Modal, Input, Badge, Avatar
- **Reviews & ratings:** 5-star rating, review form, list, average display
- **Theme:** Light/dark toggle (persisted in `localStorage`)
- **Bonus:** Notification dropdown, loading skeleton component, empty state component, protected route logic (mock auth)
- **Layout:** Sticky nav with logo, links, theme toggle, notifications, avatar

## Mock data

All data is in `lib/mockData.ts`: user, skills, sessions, messages, notifications, teachers, conversations, reviews, time slots. Replace with real API calls when wiring the backend.

## Project structure

```
app/
  globals.css       # Design tokens, dark mode variables
  layout.tsx        # Root layout, theme, protected route
  page.tsx          # Landing
  login/            # Auth pages
  register/
  dashboard/
  profile/
  skills/
  messages/
  schedule/
components/
  ThemeProvider.tsx
  ProtectedRoute.tsx
  Nav.tsx, Footer.tsx
  Reviews.tsx, Skeleton.tsx, EmptyState.tsx
  ui/               # Button, Card, Modal, Input, Badge, Avatar
lib/
  mockData.ts
```

## Design

- Modern SaaS look: soft shadows, rounded corners (2xl), smooth hovers
- Typography: DM Sans (Google Fonts)
- Spacing and grid used consistently across pages
