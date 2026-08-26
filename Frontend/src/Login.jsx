import { Link, useNavigate } from "react-router-dom";
import {
  HeartPulse,
  Mail,
  Lock,
  Eye,
  EyeOff,
  ArrowLeft,
  ShieldCheck,
} from "lucide-react";
import { useState } from "react";

function Login() {
  const navigate = useNavigate();

  const [showPassword, setShowPassword] = useState(false);
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");

  function handleLogin(event) {
    event.preventDefault();

    if (!email || !password) {
      alert("Please enter your email and password.");
      return;
    }

    // Temporary frontend login.
    // Real authentication will be connected later.
    navigate("/hospitals");
  }

  return (
    <div className="login-page">

      {/* LEFT SIDE */}
      <div className="login-visual">
        <Link to="/" className="login-logo">
          <div className="logo-icon">
            <HeartPulse size={25} />
          </div>

          <span>
            Well<span>Nect</span>
          </span>
        </Link>

        <div className="login-visual-content">
          <div className="login-badge">
            <ShieldCheck size={17} />
            Trusted Healthcare Platform
          </div>

          <h1>
            Healthcare
            <br />
            <span>made simpler.</span>
          </h1>

          <p>
            Find nearby hospitals, compare services,
            discover the best options and navigate with
            confidence.
          </p>
        </div>

        <div className="login-image-wrapper">
          <img
            src="https://images.unsplash.com/photo-1551076805-e1869033e561?auto=format&fit=crop&w=1000&q=85"
            alt="Healthcare"
          />
        </div>
      </div>

      {/* RIGHT SIDE */}
      <div className="login-form-section">

        <Link to="/" className="back-home">
          <ArrowLeft size={18} />
          Back to home
        </Link>

        <div className="login-card">

          <div className="mobile-login-logo">
            <div className="logo-icon">
              <HeartPulse size={23} />
            </div>

            <span>
              Well<span>Nect</span>
            </span>
          </div>

          <div className="login-heading">
            <h2>Welcome back</h2>

            <p>
              Sign in to continue to your WellNect account.
            </p>
          </div>

          <form onSubmit={handleLogin}>

            {/* EMAIL */}
            <div className="form-group">
              <label>Email address</label>

              <div className="input-wrapper">
                <Mail size={19} />

                <input
                  type="email"
                  placeholder="you@example.com"
                  value={email}
                  onChange={(event) =>
                    setEmail(event.target.value)
                  }
                  required
                />
              </div>
            </div>

            {/* PASSWORD */}
            <div className="form-group">
              <div className="password-label">
                <label>Password</label>

                <button
                  type="button"
                  className="forgot-btn"
                  onClick={() =>
                    alert("Password recovery will be added next.")
                  }
                >
                  Forgot password?
                </button>
              </div>

              <div className="input-wrapper">
                <Lock size={19} />

                <input
                  type={showPassword ? "text" : "password"}
                  placeholder="Enter your password"
                  value={password}
                  onChange={(event) =>
                    setPassword(event.target.value)
                  }
                  required
                />

                <button
                  type="button"
                  className="password-toggle"
                  onClick={() =>
                    setShowPassword(!showPassword)
                  }
                >
                  {showPassword ? (
                    <EyeOff size={19} />
                  ) : (
                    <Eye size={19} />
                  )}
                </button>
              </div>
            </div>

            {/* REMEMBER */}
            <div className="remember-row">
              <label>
                <input type="checkbox" />
                <span>Remember me</span>
              </label>
            </div>

            {/* LOGIN */}
            <button type="submit" className="login-submit">
              Sign in
            </button>

          </form>

          {/* DIVIDER */}
          <div className="divider">
            <span>OR</span>
          </div>

          {/* GOOGLE */}
          <button
            className="google-btn"
            onClick={() =>
              alert(
                "Google authentication will be connected with OAuth."
              )
            }
          >
            <span className="google-icon">G</span>
            Continue with Google
          </button>

          {/* REGISTER */}
          <p className="register-text">
            Don't have an account?

            <button
              onClick={() =>
                alert("Registration page will be added next.")
              }
            >
              Create account
            </button>
          </p>

          <div className="login-security">
            <ShieldCheck size={16} />
            Your account security matters to us.
          </div>

        </div>
      </div>
    </div>
  );
}

export default Login;