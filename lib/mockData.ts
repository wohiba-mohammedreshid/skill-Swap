export const mockUser = {
  id: "u1",
  name: "Alex Morgan",
  email: "alex@example.com",
  avatar: "/avatars/1.jpg",
  bio: "Product designer & guitar enthusiast. Love teaching and learning.",
  location: "San Francisco, CA",
  rating: 4.8,
  reviewCount: 24,
  skillsTeaching: [
    { name: "UI/UX Design", proficiency: "Expert" },
    { name: "Guitar", proficiency: "Intermediate" },
  ],
  skillsLearning: [
    { name: "Spanish", proficiency: "Beginner" },
    { name: "Photography", proficiency: "Beginner" },
  ],
  availability: ["Mon 2-6pm", "Wed 10am-2pm", "Fri 4-8pm"],
};

export const mockSkillsTeach = [
  { id: "s1", name: "UI/UX Design", sessions: 12 },
  { id: "s2", name: "Guitar", sessions: 8 },
];

export const mockSkillsLearn = [
  { id: "s3", name: "Spanish", progress: "3 sessions" },
  { id: "s4", name: "Photography", progress: "1 session" },
];

export const mockUpcomingSessions = [
  { id: "ses1", title: "Spanish Conversation", with: "Maria G.", date: "Feb 18, 2:00 PM", mode: "Virtual" },
  { id: "ses2", title: "Guitar Basics", with: "Jake T.", date: "Feb 20, 5:00 PM", mode: "In-person" },
];

export const mockRecentMessages = [
  { id: "m1", from: "Maria G.", preview: "See you tomorrow for Spanish!", time: "2h ago", unread: true },
  { id: "m2", from: "Jake T.", preview: "Thanks for the session!", time: "1d ago", unread: false },
];

export const mockNotifications = [
  { id: "n1", text: "Maria accepted your session request", time: "10m ago", read: false },
  { id: "n2", text: "New review from Jake T.", time: "1h ago", read: true },
];

export const mockTeachers = [
  { id: "t1", name: "Maria Garcia", skill: "Spanish", rating: 4.9, bio: "Native speaker, 5+ years teaching.", avatar: "/avatars/2.jpg", location: "SF" },
  { id: "t2", name: "Jake Thompson", skill: "Guitar", rating: 4.7, bio: "Blues & rock. Patient teacher.", avatar: "/avatars/3.jpg", location: "Oakland" },
  { id: "t3", name: "Sam Lee", skill: "Photography", rating: 5.0, bio: "Portrait & street photography.", avatar: "/avatars/4.jpg", location: "SF" },
  { id: "t4", name: "Jordan Kim", skill: "React/Next.js", rating: 4.8, bio: "Frontend dev. Love mentoring.", avatar: "/avatars/5.jpg", location: "Remote" },
];

export const mockConversations = [
  { id: "c1", name: "Maria Garcia", lastMessage: "See you tomorrow!", time: "2h ago", unread: true, online: true },
  { id: "c2", name: "Jake Thompson", lastMessage: "Thanks for the session!", time: "1d ago", unread: false, online: false },
];

export const mockMessages = [
  { id: "msg1", sender: "them", text: "Hola! Ready for our session tomorrow?", time: "10:30 AM" },
  { id: "msg2", sender: "me", text: "Yes! Looking forward to it.", time: "10:32 AM" },
  { id: "msg3", sender: "them", text: "See you then. We'll practice conversation.", time: "10:33 AM" },
];

export const mockReviews = [
  { id: "r1", author: "Jake T.", rating: 5, text: "Alex is an amazing guitar teacher. Very patient and clear.", date: "Feb 10, 2025" },
  { id: "r2", author: "Maria G.", rating: 5, text: "Great design feedback. Helped me improve my portfolio a lot.", date: "Feb 5, 2025" },
];

export const mockTimeSlots = [
  "9:00 AM", "10:00 AM", "11:00 AM", "12:00 PM", "2:00 PM", "3:00 PM", "4:00 PM", "5:00 PM", "6:00 PM",
];
