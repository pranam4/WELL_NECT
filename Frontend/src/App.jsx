import { BrowserRouter, Routes, Route, Link } from "react-router-dom";
import {
  MapPin,
  Search,
  Star,
  ArrowRight,
  HeartPulse,
  ShieldCheck,
  Clock3,
  Navigation,
  Menu,
  X,
  Activity,
} from "lucide-react";
import { useState } from "react";

import "./App.css";

// REAL LOGIN PAGE
import LoginPage from "./Login";

// ============================================================
// HOME PAGE
// ============================================================

function Home() {
  const [menuOpen, setMenuOpen] = useState(false);

  return (
    <div className="app">

      {/* NAVBAR */}
      <nav className="navbar">

        <Link to="/" className="logo">
          <div className="logo-icon">
            <HeartPulse size={25} />
          </div>

          <div>
            <span className="logo-main">Well</span>
            <span className="logo-accent">Nect</span>
          </div>
        </Link>

        <div className={`nav-links ${menuOpen ? "mobile-open" : ""}`}>

          <Link
            to="/hospitals"
            onClick={() => setMenuOpen(false)}
          >
            Hospitals
          </Link>

          <Link
            to="/ranking"
            onClick={() => setMenuOpen(false)}
          >
            Ranking
          </Link>

          <Link
            to="/services"
            onClick={() => setMenuOpen(false)}
          >
            Services
          </Link>

          <Link
            to="/route"
            onClick={() => setMenuOpen(false)}
          >
            Navigation
          </Link>

          <Link
            to="/about"
            onClick={() => setMenuOpen(false)}
          >
            About
          </Link>

          <Link
            to="/login"
            className="login-btn"
            onClick={() => setMenuOpen(false)}
          >
            Login
          </Link>

        </div>

        <button
          className="menu-btn"
          onClick={() => setMenuOpen(!menuOpen)}
        >
          {menuOpen ? <X /> : <Menu />}
        </button>

      </nav>

      {/* ======================================================
          HERO
      ====================================================== */}

      <section className="hero">

        <div className="hero-content">

          <div className="hero-badge">
            <Activity size={17} />
            Smart Healthcare Navigation
          </div>

          <h1>
            Find the right
            <br />
            <span>hospital for you.</span>
          </h1>

          <p className="hero-text">
            Discover nearby hospitals, compare medical services,
            check availability and find the best route — all in one
            intelligent healthcare platform.
          </p>

          <div className="hero-actions">

            <Link
              to="/hospitals"
              className="primary-btn"
            >
              Find Hospitals
              <ArrowRight size={19} />
            </Link>

            <Link
              to="/services"
              className="secondary-btn"
            >
              Explore Services
            </Link>

          </div>

          <div className="hero-trust">

            <div>
              <ShieldCheck size={20} />
              <span>Reliable information</span>
            </div>

            <div>
              <MapPin size={20} />
              <span>Location based search</span>
            </div>

            <div>
              <Clock3 size={20} />
              <span>Fast decisions</span>
            </div>

          </div>

        </div>

        {/* HERO IMAGE */}

        <div className="hero-visual">

          <div className="image-card">

            <img
              src="https://images.unsplash.com/photo-1576091160399-112ba8d25d1d?auto=format&fit=crop&w=1000&q=85"
              alt="Healthcare professional"
            />

            <div className="floating-card location-card">

              <div className="floating-icon">
                <MapPin size={20} />
              </div>

              <div>
                <strong>Hospitals near you</strong>
                <small>Find healthcare nearby</small>
              </div>

            </div>

            <div className="floating-card rating-card">

              <Star
                size={18}
                fill="currentColor"
              />

              <strong>4.8</strong>

              <small>Top rated</small>

            </div>

          </div>

        </div>

      </section>

      {/* ======================================================
          QUICK SEARCH
      ====================================================== */}

      <section className="quick-search">

        <div className="search-heading">

          <Search size={23} />

          <div>
            <h3>What are you looking for?</h3>

            <p>
              Search hospitals and healthcare services
            </p>
          </div>

        </div>

        <div className="search-actions">

          <Link
            to="/hospitals"
            className="search-option"
          >
            <MapPin size={21} />

            <span>Nearby Hospitals</span>

            <ArrowRight size={18} />
          </Link>

          <Link
            to="/services"
            className="search-option"
          >
            <HeartPulse size={21} />

            <span>Medical Services</span>

            <ArrowRight size={18} />
          </Link>

          <Link
            to="/ranking"
            className="search-option"
          >
            <Star size={21} />

            <span>Top Hospitals</span>

            <ArrowRight size={18} />
          </Link>

        </div>

      </section>

      {/* ======================================================
          FEATURES
      ====================================================== */}

      <section className="features-section">

        <div className="section-heading">

          <span>WHY WELLNECT</span>

          <h2>
            Healthcare decisions made easier.
          </h2>

          <p>
            Everything you need to find and choose the right hospital.
          </p>

        </div>

        <div className="feature-grid">

          <FeatureCard
            icon={<MapPin />}
            title="Nearby Hospitals"
            text="Find hospitals based on your real-time location and selected search radius."
          />

          <FeatureCard
            icon={<Star />}
            title="Smart Ranking"
            text="Compare hospitals using ratings, service availability and distance."
          />

          <FeatureCard
            icon={<Navigation />}
            title="Easy Navigation"
            text="Get directions and route information to your selected hospital."
          />

          <FeatureCard
            icon={<HeartPulse />}
            title="Service Availability"
            text="Discover hospitals offering the medical services you need."
          />

        </div>

      </section>

      {/* ======================================================
          CTA
      ====================================================== */}

      <section className="cta-section">

        <div>

          <span>YOUR HEALTH MATTERS</span>

          <h2>
            Find care with confidence.
          </h2>

          <p>
            WellNect helps you make faster and smarter healthcare
            decisions.
          </p>

        </div>

        <Link
          to="/hospitals"
          className="white-btn"
        >
          Start Searching

          <ArrowRight size={19} />
        </Link>

      </section>

      {/* ======================================================
          FOOTER
      ====================================================== */}

      <footer>

        <div className="footer-logo">

          <div className="logo-icon">
            <HeartPulse size={21} />
          </div>

          <span>
            Well<span>Nect</span>
          </span>

        </div>

        <p>
          Find. Compare. Connect.
        </p>

        <div className="footer-links">

          <Link to="/about">
            About
          </Link>

          <Link to="/services">
            Services
          </Link>

          <Link to="/settings">
            Settings
          </Link>

          <Link to="/login">
            Login
          </Link>

        </div>

        <small>
          © 2026 WellNect. All rights reserved.
        </small>

      </footer>

    </div>
  );
}

// ============================================================
// FEATURE CARD
// ============================================================

function FeatureCard({
  icon,
  title,
  text,
}) {
  return (
    <div className="feature-card">

      <div className="feature-icon">
        {icon}
      </div>

      <h3>
        {title}
      </h3>

      <p>
        {text}
      </p>

      <ArrowRight
        className="feature-arrow"
        size={20}
      />

    </div>
  );
}

// ============================================================
// TEMPORARY HOSPITAL PAGE
// ============================================================

function Hospitals() {
  return (
    <Page
      title="Nearby Hospitals"
      text="Hospital search and radius selection will be connected here."
    />
  );
}

// ============================================================
// TEMPORARY RANKING PAGE
// ============================================================

function Ranking() {
  return (
    <Page
      title="Smart Hospital Ranking"
      text="Your Member 11 ranking system will be connected here."
    />
  );
}

// ============================================================
// TEMPORARY SERVICES PAGE
// ============================================================

function Services() {
  return (
    <Page
      title="Medical Services"
      text="Hospital service availability will be connected here."
    />
  );
}

// ============================================================
// TEMPORARY ROUTE PAGE
// ============================================================

function RoutePage() {
  return (
    <Page
      title="Navigation"
      text="Your Member 12 route service will be connected here."
    />
  );
}

// ============================================================
// ABOUT
// ============================================================

function About() {
  return (
    <Page
      title="About WellNect"
      text="Hospital Service Comparison and Navigation Platform."
    />
  );
}

// ============================================================
// SETTINGS
// ============================================================

function Settings() {
  return (
    <Page
      title="Settings"
      text="WellNect preferences and account settings."
    />
  );
}

// ============================================================
// SIMPLE PAGE
// ============================================================

function Page({
  title,
  text,
}) {
  return (
    <div className="simple-page">

      <Link
        to="/"
        className="back-link"
      >
        ← Back to WellNect
      </Link>

      <div className="simple-content">

        <HeartPulse size={50} />

        <h1>
          {title}
        </h1>

        <p>
          {text}
        </p>

      </div>

    </div>
  );
}

// ============================================================
// APP
// ============================================================

function App() {
  return (
    <BrowserRouter>

      <Routes>

        {/* HOME */}
        <Route
          path="/"
          element={<Home />}
        />

        {/* REAL LOGIN PAGE */}
        <Route
          path="/login"
          element={<LoginPage />}
        />

        {/* OTHER PAGES */}
        <Route
          path="/hospitals"
          element={<Hospitals />}
        />

        <Route
          path="/ranking"
          element={<Ranking />}
        />

        <Route
          path="/services"
          element={<Services />}
        />

        <Route
          path="/route"
          element={<RoutePage />}
        />

        <Route
          path="/about"
          element={<About />}
        />

        <Route
          path="/settings"
          element={<Settings />}
        />

      </Routes>

    </BrowserRouter>
  );
}

export default App;