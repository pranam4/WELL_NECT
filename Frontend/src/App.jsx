import { useState } from "react";
import ServicesPage from "./pages/ServicesPage";
import HospitalsPage from "./pages/HospitalsPage";

function App() {
  const [page, setPage] = useState("home");

  const [loggedIn, setLoggedIn] = useState(
    localStorage.getItem("wellnect_logged_in") === "true"
  );

  const [userEmail, setUserEmail] = useState(
    localStorage.getItem("wellnect_email") || ""
  );

  function navigate(targetPage) {
    setPage(targetPage);

    window.scrollTo({
      top: 0,
      behavior: "smooth",
    });
  }

  function handleLogin(email, token) {
    setLoggedIn(true);
    setUserEmail(email);

    localStorage.setItem(
      "wellnect_logged_in",
      "true"
    );

    localStorage.setItem(
      "wellnect_email",
      email
    );

    if (token) {
      localStorage.setItem(
        "wellnect_access_token",
        token
      );
    }

    navigate("home");
  }

  function handleLogout() {
    setLoggedIn(false);
    setUserEmail("");

    localStorage.removeItem(
      "wellnect_logged_in"
    );

    localStorage.removeItem(
      "wellnect_email"
    );

    localStorage.removeItem(
      "wellnect_access_token"
    );

    navigate("home");
  }

  /*
   * All important features require login.
   */
  function requireLogin(targetPage) {
    if (!loggedIn) {
      navigate("login");
      return;
    }

    navigate(targetPage);
  }

  /* ==========================================================
     LOGIN
  ========================================================== */

  if (page === "login") {
    return (
      <LoginPage
        onLogin={handleLogin}
        onBack={() => navigate("home")}
      />
    );
  }

  /* ==========================================================
     MEDICAL SERVICES
  ========================================================== */

  if (page === "services") {
    if (!loggedIn) {
      return (
        <LoginPage
          onLogin={handleLogin}
          onBack={() => navigate("home")}
        />
      );
    }

    return (
      <ServicesPage
        onBack={() => navigate("home")}
        onLogin={() => navigate("login")}
        loggedIn={loggedIn}
        userEmail={userEmail}
        onLogout={handleLogout}
      />
    );
  }

  /* ==========================================================
     HOSPITALS
  ========================================================== */
/* ==========================================================
   HOSPITALS
========================================================== */

if (page === "hospitals") {
  if (!loggedIn) {
    return (
      <LoginPage
        onLogin={handleLogin}
        onBack={() => navigate("home")}
      />
    );
  }

  return (
    <HospitalsPage
      service={null}
      onBack={() => navigate("home")}
    />
  );
}

  /* ==========================================================
     RANKING
  ========================================================== */

  if (page === "ranking") {
    if (!loggedIn) {
      return (
        <LoginPage
          onLogin={handleLogin}
          onBack={() => navigate("home")}
        />
      );
    }

    return (
      <SimplePage
        title="Smart Hospital Ranking"
        description="Compare hospitals based on ratings, services and distance."
        onBack={() => navigate("home")}
        onServices={() =>
          requireLogin("services")
        }
      />
    );
  }

  /* ==========================================================
     NAVIGATION
  ========================================================== */

  if (page === "navigation") {
    if (!loggedIn) {
      return (
        <LoginPage
          onLogin={handleLogin}
          onBack={() => navigate("home")}
        />
      );
    }

    return (
      <SimplePage
        title="Hospital Navigation"
        description="Find the best route to your selected hospital."
        onBack={() => navigate("home")}
        onServices={() =>
          requireLogin("services")
        }
      />
    );
  }

  /* ==========================================================
     ABOUT
  ========================================================== */

  if (page === "about") {
    return (
      <SimplePage
        title="About WellNect"
        description="WellNect is a hospital service comparison and navigation platform."
        onBack={() => navigate("home")}
        onServices={() =>
          requireLogin("services")
        }
      />
    );
  }

  /* ==========================================================
     HOME
  ========================================================== */

  return (
    <HomePage
      navigate={navigate}
      requireLogin={requireLogin}
      loggedIn={loggedIn}
      userEmail={userEmail}
      onLogout={handleLogout}
    />
  );
}
function Navbar({
  navigate,
  requireLogin,
  loggedIn,
  userEmail,
  onLogout,
}) {
  return (
    <nav style={styles.navbar}>

      <button
        onClick={() => navigate("home")}
        style={styles.logoButton}
      >
        <span style={{ color: "#17202a" }}>
          Well
        </span>

        <span style={{ color: "#0b9f8e" }}>
          Nect
        </span>
      </button>

      <div style={styles.navLinks}>

        <button
          style={styles.navLink}
          onClick={() =>
            requireLogin("hospitals")
          }
        >
          Hospitals
        </button>

        <button
          style={styles.navLink}
          onClick={() =>
            requireLogin("ranking")
          }
        >
          Ranking
        </button>

        <button
          style={styles.navLink}
          onClick={() =>
            requireLogin("services")
          }
        >
          Services
        </button>

        <button
          style={styles.navLink}
          onClick={() =>
            requireLogin("navigation")
          }
        >
          Navigation
        </button>

        <button
          style={styles.navLink}
          onClick={() =>
            navigate("about")
          }
        >
          About
        </button>

        {!loggedIn ? (
          <button
            style={styles.loginButton}
            onClick={() =>
              navigate("login")
            }
          >
            Login
          </button>
        ) : (
          <div style={styles.userArea}>

            <span style={styles.userText}>
              {userEmail}
            </span>

            <button
              style={styles.logoutButton}
              onClick={onLogout}
            >
              Logout
            </button>

          </div>
        )}

      </div>
    </nav>
  );
}
/* ============================================================
   HOME PAGE
============================================================ */

function HomePage({
  navigate,
  requireLogin,
  loggedIn,
  userEmail,
  onLogout,
}) {
  return (
    <div style={styles.app}>
      <Navbar
  navigate={navigate}
  requireLogin={requireLogin}
  loggedIn={loggedIn}
  userEmail={userEmail}
  onLogout={onLogout}
/>

      {/* HERO */}

      <section style={styles.hero}>
        <div style={styles.heroText}>
          <div style={styles.badge}>
            Smart Healthcare Navigation
          </div>

          <h1 style={styles.heroTitle}>
            Find the right
            <br />
            <span style={styles.greenText}>
              hospital for you.
            </span>
          </h1>

          <p style={styles.heroDescription}>
            Discover nearby hospitals, compare medical
            services, check availability and find the best
            route — all in one intelligent healthcare
            platform.
          </p>

          <div style={styles.heroButtons}>
            <button
              style={styles.primaryButton}
              onClick={() => navigate("hospitals")}
            >
              Find Hospitals →
            </button>

            <button
              style={styles.secondaryButton}
              onClick={() => navigate("services")}
            >
              Explore Services
            </button>
          </div>
        </div>

        <div style={styles.heroImageWrapper}>
          <img
            src="https://images.unsplash.com/photo-1576091160399-112ba8d25d1d?auto=format&fit=crop&w=1200&q=85"
            alt="Healthcare professional"
            style={styles.heroImage}
          />

          <div style={styles.imageBadge}>
            <strong>Healthcare made easier</strong>
            <span>Find. Compare. Connect.</span>
          </div>
        </div>
      </section>

      {/* QUICK SEARCH */}

      <section style={styles.quickSearch}>
        <h2 style={styles.quickTitle}>
          What are you looking for?
        </h2>

        <p style={styles.muted}>
          Choose a healthcare option to get started.
        </p>

        <div style={styles.quickGrid}>
          <QuickCard
            icon="📍"
            title="Nearby Hospitals"
            onClick={() => navigate("hospitals")}
          />

          <QuickCard
            icon="🩺"
            title="Medical Services"
            onClick={() => navigate("services")}
          />

          <QuickCard
            icon="⭐"
            title="Top Hospitals"
            onClick={() => navigate("ranking")}
          />
        </div>
      </section>

      {/* FEATURE SECTION */}

      <section style={styles.featureSection}>
        <div style={styles.centerHeading}>
          <div style={styles.sectionLabel}>
            WHY WELLNECT
          </div>

          <h2 style={styles.sectionTitle}>
            Healthcare decisions made easier.
          </h2>

          <p style={styles.muted}>
            Everything you need to find and choose the
            right hospital.
          </p>
        </div>

        <div style={styles.featureGrid}>
          <Feature
            icon="📍"
            title="Nearby Hospitals"
            text="Find hospitals near your location."
          />

          <Feature
            icon="⭐"
            title="Smart Ranking"
            text="Compare hospitals using useful information."
          />

          <Feature
            icon="🧭"
            title="Easy Navigation"
            text="Find routes to your selected hospital."
          />

          <Feature
            icon="🩺"
            title="Service Availability"
            text="Find hospitals offering required services."
          />
        </div>
      </section>

      {/* CTA */}

      <section style={styles.cta}>
        <div>
          <div style={styles.ctaLabel}>
            YOUR HEALTH MATTERS
          </div>

          <h2 style={styles.ctaTitle}>
            Find care with confidence.
          </h2>

          <p style={{ color: "#d5eeee" }}>
            WellNect helps you make faster and smarter
            healthcare decisions.
          </p>
        </div>

        <button
          style={styles.whiteButton}
          onClick={() => navigate("services")}
        >
          Explore Medical Care →
        </button>
      </section>

      <Footer />
    </div>
  );
}

/* ============================================================
   LOGIN PAGE
============================================================ */

function LoginPage({ onLogin, onBack }) {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
function submitLogin(event) {
  event.preventDefault();

  setError("");

  // Check email
  if (!email.trim()) {
    setError("Please enter your Gmail address.");
    return;
  }

  if (!email.includes("@")) {
    setError("Please enter a valid Gmail address.");
    return;
  }

  // Check password
  if (!password.trim()) {
    setError("Please enter your password.");
    return;
  }

  // Demo login:
  // Any valid-looking email + non-empty password
  // will be accepted.
  onLogin(email.trim());
}
  return (
    <div style={styles.loginPage}>
      <div style={styles.loginImage}>
        <img
          src="https://images.unsplash.com/photo-1576091160399-112ba8d25d1d?auto=format&fit=crop&w=1200&q=85"
          alt="Healthcare"
          style={styles.loginImageFull}
        />

        <div style={styles.loginImageOverlay}>
          <h1>WellNect</h1>

          <p>
            Find. Compare. Connect.
          </p>
        </div>
      </div>

      <div style={styles.loginPanel}>
        <button
          onClick={onBack}
          style={styles.loginBack}
        >
          ← Back
        </button>

        <div style={styles.loginBox}>
          <div style={styles.loginLogo}>
            <span>Well</span>
            <strong>Nect</strong>
          </div>

          <h1 style={styles.loginTitle}>
            Welcome back
          </h1>

          <p style={styles.loginSubtitle}>
            Sign in to continue to WellNect.
          </p>

          <form onSubmit={submitLogin}>
            <label style={styles.label}>
              Email address
            </label>

            <input
              type="email"
              placeholder="you@example.com"
              value={email}
              onChange={(e) =>
                setEmail(e.target.value)
              }
              style={styles.loginInput}
            />

            <label style={styles.label}>
              Password
            </label>

            <input
              type="password"
              placeholder="Enter your password"
              value={password}
              onChange={(e) =>
                setPassword(e.target.value)
              }
              style={styles.loginInput}
            />

            {error && (
              <div style={styles.errorBox}>
                {error}
              </div>
            )}

            <button
              type="submit"
              style={styles.loginSubmit}
            >
              Login
            </button>
          </form>
        </div>
      </div>
    </div>
  );
}

/* ============================================================
   SIMPLE PAGE
============================================================ */

function SimplePage({
  title,
  description,
  onBack,
  onServices,
}) {
  return (
    <div style={styles.app}>
      <main style={styles.simplePage}>
        <div style={styles.simpleCard}>
          <div style={styles.logoSmall}>
            Well<span>Nect</span>
          </div>

          <div style={styles.simpleIcon}>
            🏥
          </div>

          <h1>{title}</h1>

          <p>{description}</p>

          <div style={styles.simpleButtons}>
            <button
              onClick={onBack}
              style={styles.primaryButton}
            >
              ← Dashboard
            </button>

            <button
              onClick={onServices}
              style={styles.secondaryButton}
            >
              Medical Services
            </button>
          </div>
        </div>
      </main>
    </div>
  );
}

/* ============================================================
   SMALL COMPONENTS
============================================================ */

function QuickCard({ icon, title, onClick }) {
  return (
    <button
      onClick={onClick}
      style={styles.quickCard}
    >
      <span style={styles.quickIcon}>{icon}</span>

      <span style={styles.quickCardTitle}>
        {title}
      </span>

      <span style={styles.arrow}>→</span>
    </button>
  );
}

function Feature({ icon, title, text }) {
  return (
    <div style={styles.featureCard}>
      <div style={styles.featureIcon}>
        {icon}
      </div>

      <h3>{title}</h3>

      <p>{text}</p>
    </div>
  );
}

function Footer() {
  return (
    <footer style={styles.footer}>
      <div style={styles.footerLogo}>
        Well<span>Nect</span>
      </div>

      <p>Find. Compare. Connect.</p>

      <small>
        © 2026 WellNect. All rights reserved.
      </small>
    </footer>
  );
}

/* ============================================================
   STYLES
============================================================ */

const styles = {
  app: {
    minHeight: "100vh",
    background: "#f6f9fc",
    fontFamily:
      "Arial, Helvetica, sans-serif",
    color: "#17202a",
  },

  navbar: {
    height: "72px",
    background: "#ffffff",
    display: "flex",
    alignItems: "center",
    justifyContent: "space-between",
    padding: "0 55px",
    boxShadow:
      "0 2px 12px rgba(0,0,0,0.06)",
    position: "sticky",
    top: 0,
    zIndex: 100,
  },

  logoButton: {
    border: "none",
    background: "transparent",
    fontSize: "27px",
    fontWeight: "800",
    cursor: "pointer",
  },

  navLinks: {
    display: "flex",
    alignItems: "center",
    gap: "25px",
  },

  navLink: {
    border: "none",
    background: "transparent",
    cursor: "pointer",
    fontSize: "15px",
    color: "#39454f",
    padding: "8px",
  },

  loginButton: {
    border: "none",
    background: "#0b9f8e",
    color: "#ffffff",
    padding: "11px 23px",
    borderRadius: "8px",
    cursor: "pointer",
    fontWeight: "700",
  },

  userArea: {
    display: "flex",
    alignItems: "center",
    gap: "12px",
  },

  userText: {
    fontSize: "13px",
    color: "#56636b",
    maxWidth: "160px",
    overflow: "hidden",
    textOverflow: "ellipsis",
  },

  logoutButton: {
    border: "1px solid #d9e2e5",
    background: "#ffffff",
    padding: "9px 15px",
    borderRadius: "7px",
    cursor: "pointer",
  },

  hero: {
    maxWidth: "1200px",
    margin: "0 auto",
    padding: "85px 30px",
    display: "grid",
    gridTemplateColumns: "1fr 1fr",
    gap: "65px",
    alignItems: "center",
  },

  heroText: {
    maxWidth: "600px",
  },

  badge: {
    display: "inline-block",
    background: "#e2f7f3",
    color: "#087f71",
    padding: "9px 16px",
    borderRadius: "25px",
    fontSize: "14px",
    fontWeight: "700",
    marginBottom: "22px",
  },

  heroTitle: {
    fontSize: "57px",
    lineHeight: "1.05",
    margin: "0 0 25px",
  },

  greenText: {
    color: "#0b9f8e",
  },

  heroDescription: {
    fontSize: "18px",
    lineHeight: "1.7",
    color: "#68737d",
  },

  heroButtons: {
    display: "flex",
    gap: "14px",
    marginTop: "30px",
  },

  primaryButton: {
    border: "none",
    background: "#0b9f8e",
    color: "#ffffff",
    padding: "14px 24px",
    borderRadius: "8px",
    cursor: "pointer",
    fontSize: "15px",
    fontWeight: "700",
  },

  secondaryButton: {
    border: "1px solid #d5dfe3",
    background: "#ffffff",
    color: "#17202a",
    padding: "14px 24px",
    borderRadius: "8px",
    cursor: "pointer",
    fontSize: "15px",
    fontWeight: "600",
  },

  heroImageWrapper: {
    height: "440px",
    borderRadius: "25px",
    overflow: "hidden",
    position: "relative",
    boxShadow:
      "0 18px 45px rgba(0,0,0,0.13)",
  },

  heroImage: {
    width: "100%",
    height: "100%",
    objectFit: "cover",
  },

  imageBadge: {
    position: "absolute",
    bottom: "25px",
    left: "25px",
    background: "rgba(255,255,255,0.95)",
    padding: "15px 18px",
    borderRadius: "12px",
    display: "flex",
    flexDirection: "column",
    gap: "5px",
  },

  quickSearch: {
    maxWidth: "1100px",
    margin: "0 auto 80px",
    background: "#ffffff",
    borderRadius: "20px",
    padding: "35px",
    boxShadow:
      "0 10px 35px rgba(0,0,0,0.07)",
  },

  quickTitle: {
    margin: 0,
    fontSize: "27px",
  },

  muted: {
    color: "#68737d",
    lineHeight: "1.6",
  },

  quickGrid: {
    display: "grid",
    gridTemplateColumns:
      "repeat(3, 1fr)",
    gap: "16px",
    marginTop: "25px",
  },

  quickCard: {
    display: "flex",
    alignItems: "center",
    gap: "15px",
    border: "1px solid #e2e9ec",
    background: "#ffffff",
    padding: "20px",
    borderRadius: "12px",
    cursor: "pointer",
    textAlign: "left",
  },

  quickIcon: {
    fontSize: "25px",
  },

  quickCardTitle: {
    fontWeight: "700",
    flex: 1,
  },

  arrow: {
    color: "#0b9f8e",
    fontSize: "20px",
  },

  featureSection: {
    background: "#ffffff",
    padding: "85px 30px",
  },

  centerHeading: {
    textAlign: "center",
    maxWidth: "700px",
    margin: "0 auto",
  },

  sectionLabel: {
    color: "#0b9f8e",
    fontSize: "13px",
    fontWeight: "800",
    letterSpacing: "1px",
  },

  sectionTitle: {
    fontSize: "38px",
    margin: "12px 0",
  },

  featureGrid: {
    maxWidth: "1100px",
    margin: "45px auto 0",
    display: "grid",
    gridTemplateColumns:
      "repeat(4, 1fr)",
    gap: "20px",
  },

  featureCard: {
    background: "#f6f9fc",
    padding: "25px",
    borderRadius: "15px",
  },

  featureIcon: {
    fontSize: "28px",
    marginBottom: "15px",
  },

  featureCardText: {
    color: "#68737d",
  },

  cta: {
    background: "#0b9f8e",
    color: "#ffffff",
    padding: "55px max(30px, calc((100% - 1100px) / 2))",
    display: "flex",
    alignItems: "center",
    justifyContent: "space-between",
    gap: "30px",
  },

  ctaLabel: {
    fontSize: "13px",
    fontWeight: "800",
    letterSpacing: "1px",
  },

  ctaTitle: {
    fontSize: "34px",
    margin: "10px 0",
  },

  whiteButton: {
    background: "#ffffff",
    color: "#087f71",
    border: "none",
    padding: "14px 22px",
    borderRadius: "8px",
    cursor: "pointer",
    fontWeight: "700",
    whiteSpace: "nowrap",
  },

  footer: {
    background: "#17202a",
    color: "#ffffff",
    textAlign: "center",
    padding: "45px 20px",
  },

  footerLogo: {
    fontSize: "25px",
    fontWeight: "800",
  },

  footerSpan: {
    color: "#36c6b2",
  },

  servicesPage: {
    maxWidth: "1200px",
    margin: "0 auto",
    padding: "45px 30px 100px",
  },

  backButton: {
    border: "none",
    background: "transparent",
    color: "#087f71",
    fontSize: "15px",
    fontWeight: "700",
    cursor: "pointer",
    padding: "8px 0",
  },

  servicesHeading: {
    textAlign: "center",
    marginTop: "35px",
  },

  servicesTitle: {
    fontSize: "46px",
    margin: "12px 0",
  },

  servicesDescription: {
    color: "#68737d",
    fontSize: "17px",
  },

  searchBox: {
    maxWidth: "700px",
    margin: "40px auto 15px",
    background: "#ffffff",
    border: "1px solid #dce5e8",
    borderRadius: "12px",
    display: "flex",
    alignItems: "center",
    padding: "0 15px",
  },

  searchIcon: {
    fontSize: "27px",
    color: "#0b9f8e",
  },

  searchInput: {
    flex: 1,
    border: "none",
    outline: "none",
    padding: "17px 12px",
    fontSize: "16px",
    background: "transparent",
  },

  clearButton: {
    border: "none",
    background: "#e4f6f3",
    color: "#087f71",
    padding: "8px 12px",
    borderRadius: "6px",
    cursor: "pointer",
  },

  resultText: {
    textAlign: "center",
    color: "#68737d",
    marginBottom: "30px",
  },

  serviceGrid: {
    display: "grid",
    gridTemplateColumns:
      "repeat(4, 1fr)",
    gap: "22px",
  },

  serviceCard: {
    background: "#ffffff",
    borderRadius: "16px",
    overflow: "hidden",
    border: "1px solid #e2e9ec",
    cursor: "pointer",
    boxShadow:
      "0 6px 20px rgba(0,0,0,0.05)",
    transition:
      "transform 0.2s, box-shadow 0.2s",
  },

  serviceImageWrapper: {
    height: "175px",
    position: "relative",
    overflow: "hidden",
  },

  serviceImage: {
    width: "100%",
    height: "100%",
    objectFit: "cover",
  },

  serviceImageOverlay: {
    position: "absolute",
    inset: 0,
    background:
      "linear-gradient(transparent 50%, rgba(0,0,0,0.35))",
  },

  serviceContent: {
    padding: "20px",
  },

  serviceName: {
    margin: "0 0 8px",
    fontSize: "20px",
  },

  serviceDescription: {
    margin: "0 0 17px",
    color: "#68737d",
    fontSize: "14px",
    lineHeight: "1.5",
  },

  serviceLink: {
    color: "#0b9f8e",
    fontWeight: "700",
    fontSize: "14px",
  },

  noResults: {
    background: "#ffffff",
    borderRadius: "15px",
    padding: "60px",
    textAlign: "center",
  },

  loginPage: {
    minHeight: "100vh",
    display: "grid",
    gridTemplateColumns: "1fr 1fr",
    background: "#ffffff",
  },

  loginImage: {
    position: "relative",
    minHeight: "100vh",
  },

  loginImageFull: {
    width: "100%",
    height: "100%",
    objectFit: "cover",
  },

  loginImageOverlay: {
    position: "absolute",
    inset: 0,
    background:
      "linear-gradient(135deg, rgba(5,60,55,0.85), rgba(5,60,55,0.15))",
    color: "#ffffff",
    display: "flex",
    flexDirection: "column",
    justifyContent: "flex-end",
    padding: "70px",
  },

  loginPanel: {
    display: "flex",
    flexDirection: "column",
    justifyContent: "center",
    padding: "50px",
    position: "relative",
  },

  loginBack: {
    position: "absolute",
    top: "35px",
    left: "50px",
    border: "none",
    background: "transparent",
    cursor: "pointer",
    color: "#087f71",
    fontWeight: "700",
  },

  loginBox: {
    maxWidth: "430px",
    width: "100%",
    margin: "0 auto",
  },

  loginLogo: {
    fontSize: "27px",
    fontWeight: "800",
    marginBottom: "45px",
  },

  loginTitle: {
    fontSize: "40px",
    margin: "0 0 10px",
  },

  loginSubtitle: {
    color: "#68737d",
    marginBottom: "35px",
  },

  label: {
    display: "block",
    fontSize: "14px",
    fontWeight: "700",
    marginBottom: "8px",
    marginTop: "20px",
  },

  loginInput: {
    width: "100%",
    boxSizing: "border-box",
    border: "1px solid #d5dfe3",
    borderRadius: "9px",
    padding: "15px",
    fontSize: "15px",
    outline: "none",
  },

  errorBox: {
    marginTop: "18px",
    padding: "12px",
    background: "#fff0f0",
    color: "#c0392b",
    borderRadius: "8px",
    fontSize: "14px",
  },

  loginSubmit: {
    width: "100%",
    marginTop: "25px",
    border: "none",
    background: "#0b9f8e",
    color: "#ffffff",
    padding: "15px",
    borderRadius: "9px",
    fontSize: "16px",
    fontWeight: "700",
    cursor: "pointer",
  },

  demoNotice: {
    marginTop: "25px",
    background: "#f0faf8",
    color: "#087f71",
    padding: "12px",
    borderRadius: "8px",
    fontSize: "13px",
    lineHeight: "1.5",
  },

  simplePage: {
    minHeight: "100vh",
    display: "flex",
    alignItems: "center",
    justifyContent: "center",
    background: "#f6f9fc",
    padding: "30px",
  },

  simpleCard: {
    maxWidth: "650px",
    width: "100%",
    background: "#ffffff",
    borderRadius: "20px",
    padding: "60px",
    textAlign: "center",
    boxShadow:
      "0 15px 40px rgba(0,0,0,0.08)",
  },

  logoSmall: {
    fontSize: "25px",
    fontWeight: "800",
  },

  simpleIcon: {
    fontSize: "55px",
    margin: "35px 0 15px",
  },

  simpleButtons: {
    display: "flex",
    justifyContent: "center",
    gap: "12px",
    marginTop: "30px",
  },
};

export default App;