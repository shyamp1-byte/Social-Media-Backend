import { useEffect, useState } from "react";
import { api } from "./api";

export default function App() {
  const [view, setView] = useState("register");
  const [me, setMe] = useState(null);
  const [msg, setMsg] = useState("");

  const [registerForm, setRegisterForm] = useState({
    username: "",
    email: "",
    password: "",
  });

  const [loginForm, setLoginForm] = useState({
    email: "",
    password: "",
  });

  const [postBody, setPostBody] = useState("");
  const [posts, setPosts] = useState([]);

  const [feedMode, setFeedMode] = useState("following"); // "following" | "explore"

  const [commentDrafts, setCommentDrafts] = useState({});
  const [commentsByPost, setCommentsByPost] = useState({});

  const [likesByPost, setLikesByPost] = useState({});

  const [followUserId, setFollowUserId] = useState("");

  async function refreshMe() {
    try {
      const data = await api("/auth/me");
      setMe(data);
      setMsg("");
    } catch (err) {
      setMe(null);
      setMsg(err.message);
    }
  }

  useEffect(() => {
    async function init() {
      try {
        const data = await api("/auth/me");
        setMe(data);
        await loadPosts("following");
      } catch {}
    }
    init();
  }, []);

  async function onRegister(e) {
    e.preventDefault();
    setMsg("");
    try {
      await api("/auth/register", { method: "POST", body: registerForm });
      setMsg("Registered. Now login.");
      setView("login");
    } catch (err) {
      setMsg(err.message);
    }
  }

  async function onLogin(e) {
    e.preventDefault();
    setMsg("");
    try {
      await api("/auth/login", { method: "POST", body: loginForm });
      await refreshMe();
      setFeedMode("following");
      await loadPosts("following");
      setMsg("Logged in.");
    } catch (err) {
      setMsg(err.message);
    }
  }

  async function onLogout() {
    setMsg("");
    try {
      await api("/auth/logout", { method: "POST" });
      await refreshMe();
      setPosts([]);
      setMsg("Logged out.");
    } catch (err) {
      setMsg(err.message);
    }
  }

  async function createPost(e) {
    e.preventDefault();
    setMsg("");
    try {
      await api("/posts", { method: "POST", body: { content: postBody } });
      setPostBody("");
      await loadPosts();
    } catch (err) {
      setMsg(err.message);
    }
  }

  async function deletePost(id) {
    setMsg("");
    try {
      await api(`/posts/${id}`, { method: "DELETE" });
      setPosts((prev) => prev.filter((p) => p.id !== id));
    } catch (err) {
      setMsg(err.message);
    }
  }

  async function loadPosts(mode = feedMode) {
    setMsg("");
    try {
      const path = mode === "explore" ? "/feed/explore" : "/feed";
      const data = await api(path);
      setPosts(data);
    } catch (err) {
      setMsg(err.message);
    }
  }

  async function loadComments(postId) {
    setMsg("");
    try {
      const data = await api(`/posts/${postId}/comments`);
      setCommentsByPost((prev) => ({ ...prev, [postId]: data }));
    } catch (err) {
      setMsg(err.message);
    }
  }

  async function createComment(postId, e) {
    e.preventDefault();
    const content = (commentDrafts[postId] ?? "").trim();
    if (!content) return;

    setMsg("");
    try {
      await api(`/posts/${postId}/comments`, {
        method: "POST",
        body: { content },
      });
      setCommentDrafts((prev) => ({ ...prev, [postId]: "" }));
      await loadComments(postId);
    } catch (err) {
      setMsg(err.message);
    }
  }

  function toggleComments(postId) {
    const has = commentsByPost[postId];
    if (has) {
      setCommentsByPost((prev) => {
        const copy = { ...prev };
        delete copy[postId];
        return copy;
      });
    } else {
      loadComments(postId);
    }
  }

    async function loadLikes(postId) {
    setMsg("");
    try {
      const data = await api(`/posts/${postId}/likes`);
      setLikesByPost((prev) => ({ ...prev, [postId]: data }));
    } catch (err) {
      setMsg(err.message);
    }
  }

  async function likePost(postId) {
    setMsg("");
    try {
      await api(`/posts/${postId}/like`, { method: "POST" });
      await loadLikes(postId);
    } catch (err) {
      setMsg(err.message);
    }
  }

  async function unlikePost(postId) {
    setMsg("");
    try {
      await api(`/posts/${postId}/like`, { method: "DELETE" });
      await loadLikes(postId);
    } catch (err) {
      setMsg(err.message);
    }
  }

  async function followUser() {
    setMsg("");
    const id = Number(followUserId);
    if (!Number.isInteger(id) || id <= 0) {
      setMsg("Enter a valid user id");
      return;
    }
    try {
      await api(`/${id}/follow`, { method: "POST" });
      setMsg(`Following user ${id}`);
    } catch (err) {
      setMsg(err.message);
    }
  }

  async function unfollowUser() {
    setMsg("");
    const id = Number(followUserId);
    if (!Number.isInteger(id) || id <= 0) {
      setMsg("Enter a valid user id");
      return;
    }
    try {
      await api(`/${id}/follow`, { method: "DELETE" });
      setMsg(`Unfollowed user ${id}`);
    } catch (err) {
      setMsg(err.message);
    }
  }

  const styles = {
    page: {minHeight: "100vh", width: "100vw", background: "#0b0f16", color: "#e6edf3", fontFamily: "system-ui", padding: 24, boxSizing: "border-box"},
    shell: {width: "100%", height: "100%", display: "grid", gap: 16},
    header: {display: "grid", gridTemplateColumns: "1fr auto", alignItems: "center", padding: "14px 16px", border: "1px solid rgba(255,255,255,0.10)", borderRadius: 14, background: "rgba(255,255,255,0.04)"},
    title: {margin: 0, fontSize: 42, fontWeight: 700, letterSpacing: 1.2},
    nav: { display: "flex", gap: 8, flexWrap: "wrap" },
    btn: {padding: "10px 12px", borderRadius: 10, border: "1px solid rgba(255,255,255,0.16)", background: "rgba(255,255,255,0.06)", color: "#e6edf3", cursor: "pointer"},
    btnPrimary: {padding: "10px 12px", borderRadius: 10, border: "1px solid rgba(99, 102, 241, 0.55)", background: "rgba(99, 102, 241, 0.18)", color: "#e6edf3", cursor: "pointer"},
    btnDanger: {padding: "8px 10px", borderRadius: 10, border: "1px solid rgba(239, 68, 68, 0.55)", background: "rgba(239, 68, 68, 0.15)", color: "#ffd0d0", cursor: "pointer"},
    card: {overflow: "hidden", padding: 16, borderRadius: 14, border: "1px solid rgba(255,255,255,0.10)", background: "rgba(255,255,255,0.04)", backdropFilter: "blur(8px)"},
    grid: {display: "grid", gridTemplateColumns: "1fr", gap: 16},
    twoCol: {display: "grid", gridTemplateColumns: "360px 1fr", gap: 16, alignItems: "start", width: "100%"},
    sectionTitle: { margin: 0, fontSize: 14, opacity: 0.9 },
    input: {boxSizing: "border-box", width: "100%", padding: "12px 12px", borderRadius: 10, border: "1px solid rgba(255,255,255,0.12)", background: "rgba(255,255,255,0.06)", color: "#e6edf3", outline: "none"},
    muted: { opacity: 0.75, fontSize: 12 },
    msg: {padding: "10px 12px", borderRadius: 12, border: "1px solid rgba(255,255,255,0.10)", background: "rgba(255,255,255,0.04)"},
    feedHeader: {display: "flex", justifyContent: "space-between", alignItems: "center", gap: 12, marginBottom: 12},
    postCard: {borderRadius: 14, border: "1px solid rgba(255,255,255,0.10)", background: "rgba(255,255,255,0.04)", padding: 16, display: "grid", gap: 10},
    postMetaRow: {display: "flex", justifyContent: "space-between", alignItems: "center", gap: 10},
    postMeta: { fontSize: 12, opacity: 0.7 },
    postBody: { fontSize: 15, lineHeight: 1.4, whiteSpace: "pre-wrap" },
    pre: {margin: 0, fontSize: 12, opacity: 0.8, whiteSpace: "pre-wrap", background: "rgba(0,0,0,0.18)", border: "1px solid rgba(255,255,255,0.08)", borderRadius: 12, padding: 12},
  };

  return (
    <div style={styles.page}>
      <div style={styles.shell}>
        <div style={styles.header}>
          <div style={{ display: "flex", alignItems: "center", gap: 16 }}>
            <img
              src="/logo.png"
              alt="logo"
              style={{
                height: 70,
                width: 70,
                objectFit: "contain",
              }}
            />
            <h1 style={styles.title}>ShySpace</h1>
          </div>
          <div style={styles.nav}>
            {!me && (
              <>
                <button style={styles.btn} onClick={() => setView("register")}>
                  Register
                </button>
                <button style={styles.btn} onClick={() => setView("login")}>
                  Login
                </button>
              </>
            )}
            <button style={styles.btn} onClick={onLogout}>
              Logout
            </button>
          </div>
        </div>

        {msg && <div style={styles.msg}>{msg}</div>}

        {!me && view === "register" && (
          <div style={styles.card}>
            <form onSubmit={onRegister} style={styles.grid}>
              <h3 style={{ margin: 0 }}>Create account</h3>
              <input
                style={styles.input}
                placeholder="username"
                value={registerForm.username}
                onChange={(e) => setRegisterForm({ ...registerForm, username: e.target.value })}
              />
              <input
                style={styles.input}
                placeholder="email"
                value={registerForm.email}
                onChange={(e) => setRegisterForm({ ...registerForm, email: e.target.value })}
              />
              <input
                style={styles.input}
                placeholder="password"
                type="password"
                value={registerForm.password}
                onChange={(e) => setRegisterForm({ ...registerForm, password: e.target.value })}
              />
              <button style={styles.btnPrimary} type="submit">
                Create account
              </button>
            </form>
          </div>
        )}

        {!me && view === "login" && (
          <div style={styles.card}>
            <form onSubmit={onLogin} style={styles.grid}>
              <h3 style={{ margin: 0 }}>Login</h3>
              <input
                style={styles.input}
                placeholder="email"
                value={loginForm.email}
                onChange={(e) => setLoginForm({ ...loginForm, email: e.target.value })}
              />
              <input
                style={styles.input}
                placeholder="password"
                type="password"
                value={loginForm.password}
                onChange={(e) => setLoginForm({ ...loginForm, password: e.target.value })}
              />
              <button style={styles.btnPrimary} type="submit">
                Login
              </button>
            </form>
          </div>
        )}

        {me && (
          <div style={styles.twoCol}>
            <div style={styles.card}>
              <div style={{ display: "grid", gap: 10 }}>
                <div>
                  <div style={styles.sectionTitle}>Signed in</div>
                  <div style={{ fontSize: 16, fontWeight: 600 }}>
                    {me.username ?? me.email ?? "user"}
                  </div>
                  <div style={styles.muted}>{me.email}</div>
                </div>
                <div style={{ marginTop: 12, display: "grid", gap: 10 }}>
                  <div style={styles.sectionTitle}>Follow users</div>
                  <div style={{ display: "flex", gap: 8 }}>
                    <input
                      style={styles.input}
                      placeholder="User id (e.g. 2)"
                      value={followUserId}
                      onChange={(e) => setFollowUserId(e.target.value)}
                    />
                    <button style={styles.btnPrimary} onClick={followUser}>
                      Follow
                    </button>
                    <button style={styles.btn} onClick={unfollowUser}>
                      Unfollow
                    </button>
                  </div>
                </div>
                <div>
                  <div style={styles.sectionTitle}>Account JSON</div>
                  <pre style={styles.pre}>{JSON.stringify(me, null, 2)}</pre>
                </div>

                <div>
                  <div style={styles.sectionTitle}>Create Post</div>
                  <form onSubmit={createPost} style={{ display: "grid", gap: 10, marginTop: 10 }}>
                    <input
                      style={styles.input}
                      placeholder="What's on your mind?"
                      value={postBody}
                      onChange={(e) => setPostBody(e.target.value)}
                    />
                    <button style={styles.btnPrimary} type="submit" disabled={!postBody.trim()}>
                      Post
                    </button>
                  </form>
                </div>
              </div>
            </div>

            <div style={styles.card}>
              <div style={styles.feedHeader}>
                <div>
                  <div style={styles.sectionTitle}>Feed</div>
                  <div style={styles.muted}>{posts.length} posts</div>
                </div>
                <div style={{ display: "flex", gap: 8, alignItems: "center" }}>
                  <button
                    style={feedMode === "following" ? styles.btnPrimary : styles.btn}
                    onClick={() => {
                      setFeedMode("following");
                      loadPosts("following");
                    }}
                  >
                    Following
                  </button>
                  <button
                    style={feedMode === "explore" ? styles.btnPrimary : styles.btn}
                    onClick={() => {
                      setFeedMode("explore");
                      loadPosts("explore");
                    }}
                  >
                    Explore
                  </button>
                  <button style={styles.btn} onClick={() => loadPosts()}>
                    Refresh
                  </button>
                </div>
              </div>

              <div style={{ display: "grid", gap: 12 }}>
                {posts.map((p) => (
                  <div key={p.id} style={styles.postCard}>
                    <div style={styles.postMetaRow}>
                      <div style={styles.postMeta}>
                        post #{p.id} • {p.created_at ? p.created_at : ""}
                      </div>
                      {me?.id === p.author_id && (
                        <button style={styles.btnDanger} onClick={() => deletePost(p.id)}>
                          Delete
                        </button>
                      )}
                    </div>
                    <div style={styles.postBody}>{p.content ?? JSON.stringify(p)}</div>
                    <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginTop: 8 }}>
                      <div style={styles.muted}>
                        {likesByPost[p.id] ? `${likesByPost[p.id].length} likes` : "—"}
                      </div>

                      <div style={{ display: "flex", gap: 8 }}>
                        <button style={styles.btn} onClick={() => loadLikes(p.id)}>
                          Likes
                        </button>

                        {likesByPost[p.id]?.some((u) => u.id === me?.id) ? (
                          <button style={styles.btnDanger} onClick={() => unlikePost(p.id)}>
                            Unlike
                          </button>
                        ) : (
                          <button style={styles.btnPrimary} onClick={() => likePost(p.id)}>
                            Like
                          </button>
                        )}
                      </div>
                    </div>
                    <div style={{ marginTop: 10, display: "grid", gap: 10 }}>
                      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
                        <div style={styles.muted}>
                          {commentsByPost[p.id] ? `${commentsByPost[p.id].length} comments` : ""}
                        </div>
                        <button style={styles.btn} onClick={() => toggleComments(p.id)}>
                          {commentsByPost[p.id] ? "Hide" : "Comments"}
                        </button>
                      </div>

                      {commentsByPost[p.id] && (
                        <div style={{ display: "grid", gap: 8 }}>
                          {commentsByPost[p.id].map((c) => (
                            <div
                              key={c.id}
                              style={{
                                padding: 12,
                                borderRadius: 12,
                                border: "1px solid rgba(255,255,255,0.10)",
                                background: "rgba(255,255,255,0.03)",
                              }}
                            >
                              <div style={styles.postMeta}>
                                comment #{c.id} • user {c.author_id} • {c.created_at ? c.created_at : ""}
                              </div>
                              <div style={{ marginTop: 6 }}>{c.content}</div>
                            </div>
                          ))}

                          {me && (
                            <form onSubmit={(e) => createComment(p.id, e)} style={{ display: "flex", gap: 8 }}>
                              <input
                                style={styles.input}
                                placeholder="Write a comment…"
                                value={commentDrafts[p.id] ?? ""}
                                onChange={(e) =>
                                  setCommentDrafts((prev) => ({ ...prev, [p.id]: e.target.value }))
                                }
                              />
                              <button style={styles.btnPrimary} type="submit" disabled={!(commentDrafts[p.id] ?? "").trim()}>
                                Send
                              </button>
                            </form>
                          )}
                        </div>
                      )}
                    </div>
                  </div>
                ))}
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}