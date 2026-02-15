"use client";

import { useState } from "react";
import { Nav } from "@/components/Nav";
import { Avatar } from "@/components/ui/Avatar";
import { mockConversations, mockMessages } from "@/lib/mockData";
import styles from "./messages.module.css";

export default function MessagesPage() {
  const [activeId, setActiveId] = useState(mockConversations[0]?.id ?? null);
  const [input, setInput] = useState("");
  const active = mockConversations.find((c) => c.id === activeId);

  const handleSend = (e: React.FormEvent) => {
    e.preventDefault();
    if (!input.trim()) return;
    setInput("");
  };

  return (
    <>
      <Nav />
      <main className={styles.main}>
        <div className={styles.layout}>
          <aside className={styles.sidebar}>
            <div className={styles.sidebarHeader}>
              <h2>Messages</h2>
            </div>
            <ul className={styles.convList}>
              {mockConversations.map((c) => (
                <li key={c.id}>
                  <button
                    type="button"
                    className={`${styles.convBtn} ${activeId === c.id ? styles.convActive : ""}`}
                    onClick={() => setActiveId(c.id)}
                  >
                    <Avatar src={null} alt={c.name} size="md" showOnline={c.online} />
                    <div className={styles.convMeta}>
                      <span className={styles.convName}>{c.name}</span>
                      <span className={styles.convPreview}>{c.lastMessage}</span>
                      <span className={styles.convTime}>{c.time}</span>
                    </div>
                    {c.unread && <span className={styles.unreadDot} />}
                  </button>
                </li>
              ))}
            </ul>
          </aside>

          <div className={styles.chat}>
            {active ? (
              <>
                <header className={styles.chatHeader}>
                  <Avatar src={null} alt={active.name} size="md" showOnline={active.online} />
                  <div>
                    <h3>{active.name}</h3>
                    <span className={styles.onlineLabel}>{active.online ? "Online" : "Offline"}</span>
                  </div>
                </header>

                <div className={styles.messages}>
                  {mockMessages.map((m) => (
                    <div
                      key={m.id}
                      className={`${styles.bubbleWrap} ${m.sender === "me" ? styles.bubbleMe : ""}`}
                    >
                      <div className={styles.bubble}>
                        <p>{m.text}</p>
                        <span className={styles.bubbleTime}>{m.time}</span>
                      </div>
                    </div>
                  ))}
                  <div className={`${styles.bubbleWrap} ${styles.typing}`}>
                    <div className={styles.typingIndicator}>
                      <span /><span /><span />
                    </div>
                  </div>
                </div>

                <form onSubmit={handleSend} className={styles.inputWrap}>
                  <input
                    type="text"
                    placeholder="Type a message..."
                    value={input}
                    onChange={(e) => setInput(e.target.value)}
                    className={styles.chatInput}
                  />
                  <button type="submit" className={styles.sendBtn} aria-label="Send">
                    Send
                  </button>
                </form>
              </>
            ) : (
              <div className={styles.emptyChat}>
                <p>Select a conversation or start a new one from Explore Skills.</p>
              </div>
            )}
          </div>
        </div>
      </main>
    </>
  );
}
