# SkillSwap – Entity Relationship (Conceptual)

```
┌─────────────┐       ┌─────────────┐       ┌─────────────┐
│   users     │       │ user_skills │       │   skills    │
├─────────────┤       ├─────────────┤       ├─────────────┤
│ id (PK)     │───┐   │ id (PK)     │   ┌───│ id (PK)     │
│ email       │   └──▶│ user_id(FK) │───┘   │ name        │
│ password_hash│      │ skill_id(FK)│───────│ description │
│ name        │       │ skill_type  │       └─────────────┘
│ bio         │       │ proficiency │
│ location    │       └─────────────┘
│ profile_image│
│ rating      │       ┌───────────────────┐
│ role        │       │ availability_slots │
│ is_active   │       ├───────────────────┤
│ created_at │   ┌───│ user_id (FK)      │
│ updated_at │   └──▶│ day_of_week       │
└─────────────┘       │ start_time        │
       │              │ end_time          │
       │              └───────────────────┘
       │
       │    ┌─────────────┐
       ├───▶│  sessions   │◀─── skill_id → skills
       │    ├─────────────┤
       │    │ id (PK)     │
       │    │ teacher_id  │
       │    │ learner_id  │
       │    │ skill_id    │
       │    │ scheduled_at│
       │    │ duration_   │
       │    │ status      │
       │    └──────┬──────┘
       │           │
       │           ▼
       │    ┌─────────────┐
       ├───▶│   reviews  │
       │    ├─────────────┤
       │    │ session_id  │
       │    │ reviewer_id │
       │    │ reviewee_id │
       │    │ rating 1-5 │
       │    │ comment     │
       │    └─────────────┘
       │
       │    ┌─────────────┐
       └───▶│  messages  │  (sender_id, receiver_id → users)
            ├─────────────┤
            │ sender_id   │
            │ receiver_id │
            │ content     │
            └─────────────┘

       │    ┌─────────────────┐
       └───▶│  notifications │
            ├─────────────────┤
            │ user_id (FK)    │
            │ title, body     │
            │ type, read      │
            └─────────────────┘
```

## Relationships

- **User** 1:N **UserSkill** (user teaches/learns many skills)
- **Skill** 1:N **UserSkill**
- **User** 1:N **AvailabilitySlot**
- **User** 1:N **Session** (as teacher or learner)
- **Session** N:1 **Skill**
- **Session** 1:N **Review** (each participant can leave one review per session)
- **User** 1:N **Message** (sent)
- **User** 1:N **Notification**

## Indexing strategy (see init_schema.sql)

- **users**: email (unique), LOWER(email), location, rating
- **user_skills**: (user_id, skill_id, skill_type), (skill_id, skill_type)
- **sessions**: (teacher_id, scheduled_at), (learner_id, scheduled_at), status
- **messages**: (sender_id, receiver_id), (receiver_id, created_at)
- **reviews**: reviewee_id; UNIQUE(session_id, reviewer_id)
- **notifications**: (user_id, read)
