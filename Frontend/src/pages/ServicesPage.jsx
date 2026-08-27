import { useState } from "react";
import HospitalsPage from "./HospitalsPage";

/* ============================================================
   MEDICAL SERVICES DATA
   Keep your existing serviceData here.
   If you already have serviceData in another file, import it
   instead of declaring it here.
============================================================ */

const serviceData = [
  {
    name: "Cardiology",
    description: "Heart and cardiovascular care",
    image:
      "https://images.unsplash.com/photo-1628348070889-cb656235b4eb?auto=format&fit=crop&w=800&q=80",
  },
  {
    name: "Neurology",
    description: "Brain and nervous system care",
    image:
      "https://images.unsplash.com/photo-1559757175-0eb30cd8c063?auto=format&fit=crop&w=800&q=80",
  },
  {
    name: "Orthopedics",
    description: "Bone, joint and muscle treatment",
    image:
      "https://images.unsplash.com/photo-1551076805-e1869033e561?auto=format&fit=crop&w=800&q=80",
  },
  {
    name: "General Medicine",
    description: "General health consultation",
    image:
      "https://images.unsplash.com/photo-1584982751601-97dcc096659c?auto=format&fit=crop&w=800&q=80",
  },
  {
    name: "Pediatrics",
    description: "Healthcare for children",
    image:
      "https://media.istockphoto.com/id/1225414991/vector/pediatrician-doctor-landing-page-template-doctor-listens-to-a-child-with-a-stethoscope.jpg?s=1024x1024&w=is&k=20&c=Ufq2Y554V-3GGC6RdZw58T1r1AQm_eWxY4Bk_JkZc9c=",
  },
  {
    name: "Gynecology",
    description: "Women's health and reproductive care",
    image:
      "https://images.unsplash.com/photo-1576091160550-2173dba999ef?auto=format&fit=crop&w=800&q=80",
  },
  {
    name: "Oncology",
    description: "Cancer diagnosis and treatment",
    image:
      "https://images.unsplash.com/photo-1579684385127-1ef15d508118?auto=format&fit=crop&w=800&q=80",
  },
  {
    name: "Ophthalmology",
    description: "Eye and vision care",
    image:
      "https://images.unsplash.com/photo-1511174511562-5f7f18b874f8?auto=format&fit=crop&w=800&q=80",
  },
  {
    name: "ENT",
    description: "Ear, nose and throat treatment",
    image:
      "https://images.unsplash.com/photo-1559757148-5c350d0d3c56?auto=format&fit=crop&w=800&q=80",
  },
  {
    name: "Emergency Care",
    description: "Immediate medical attention",
    image:
      "https://images.unsplash.com/photo-1586773860418-d37222d8fce3?auto=format&fit=crop&w=800&q=80",
  },
  {
    name: "Radiology",
    description: "Medical imaging and diagnostics",
    image:
      "https://images.unsplash.com/photo-1516841273335-e39b37888115?auto=format&fit=crop&w=800&q=80",
  },
  {
    name: "Dentistry",
    description: "Dental and oral healthcare",
    image:
      "https://images.unsplash.com/photo-1606811971618-4486d14f3f99?auto=format&fit=crop&w=800&q=80",
  },
  {
    name: "Pulmonology",
    description: "Lung and respiratory care",
    image:
      "https://images.openai.com/static-rsc-4/x1WxD8mko7kvHghDdy7wOYIM8VLcVp9FKI_4y2Kw5f-IwgU2753WakGHixEiFoXGe74YJQFFdSDCP8gV_ZFV5RxIPZDFR6zL7IuaikFXvwIZ26dw_6BJ2J4NuiG-IrcOguMpgAN0K8j1SWQ_1NkjeFLfcn3v9XvzbKE7_wfQu9RpYvOPLm6JKWeXDjCwhvCy?purpose=fullsize",
  },
  {
    name: "Nephrology",
    description: "Kidney and renal care",
    image:
      "https://images.unsplash.com/photo-1576091160399-112ba8d25d1d?auto=format&fit=crop&w=800&q=80",
  },
  {
    name: "Psychiatry",
    description: "Mental health and psychological care",
    image:
      "https://images.unsplash.com/photo-1544027993-37dbfe43562a?auto=format&fit=crop&w=800&q=80",
  },
  {
    name: "Dermatology",
    description: "Skin, hair and nail care",
    image:
      "https://images.unsplash.com/photo-1616394584738-fc6e612e71b9?auto=format&fit=crop&w=800&q=80",
  },
  {
    name: "Pathology",
    description: "Laboratory testing and diagnosis",
    image:
      "https://images.unsplash.com/photo-1579154204601-01588f351e67?auto=format&fit=crop&w=800&q=80",
  },
  {
    name: "General Surgery",
    description: "Surgical procedures and treatment",
    image:
      "https://images.unsplash.com/photo-1551190822-a9333d879b1f?auto=format&fit=crop&w=800&q=80",
  },
  {
    name: "Infectious Disease",
    description: "Treatment of infections and diseases",
    image:
      "https://images.unsplash.com/photo-1584036561566-baf8f5f1b144?auto=format&fit=crop&w=800&q=80",
  },
  {
    name: "Critical Care",
    description: "Intensive and critical medical care",
    image:
      "https://images.unsplash.com/photo-1519494026892-80bbd2d6fd0d?auto=format&fit=crop&w=800&q=80",
  },
];
/* ============================================================
   MEDICAL SERVICES PAGE
============================================================ */

function ServicesPage({
  onBack,
  onLogin,
  loggedIn,
  userEmail,
  onLogout,
}) {
  const [search, setSearch] = useState("");

  const [selectedService, setSelectedService] =
    useState(null);

  /* ==========================================================
     FILTER SERVICES
  ========================================================== */

  const filteredServices =
    serviceData.filter((service) => {
      const searchText =
        search.toLowerCase().trim();

      return (
        service.name
          .toLowerCase()
          .includes(searchText) ||
        service.description
          .toLowerCase()
          .includes(searchText)
      );
    });

  /* ==========================================================
     SELECT SERVICE
  ========================================================== */

  function handleServiceClick(service) {
    setSelectedService(service);
  }

  /* ==========================================================
     BACK TO SERVICES
  ========================================================== */

  function goBackToServices() {
    setSelectedService(null);
  }

  /* ==========================================================
     HOSPITAL RESULTS
  ========================================================== */

  if (selectedService) {
    return (
      <HospitalsPage
        service={selectedService.name}
        onBack={goBackToServices}
      />
    );
  }

  /* ==========================================================
     SERVICES PAGE
  ========================================================== */

  return (
    <div style={styles.page}>

      {/* ======================================================
          HEADER
      ====================================================== */}

      <div style={styles.header}>

        <button
          type="button"
          onClick={onBack}
          style={styles.backButton}
        >
          ← Back to Dashboard
        </button>

        <div style={styles.sectionLabel}>
          MEDICAL CARE
        </div>

        <h1 style={styles.title}>
          Find the care you need.
        </h1>

        <p style={styles.description}>
          Explore medical departments and find
          hospitals that provide the care you need.
        </p>

      </div>

      {/* ======================================================
          SEARCH
      ====================================================== */}

      <div style={styles.searchBox}>

        <span style={styles.searchIcon}>
          ⌕
        </span>

        <input
          type="text"
          value={search}
          onChange={(e) =>
            setSearch(e.target.value)
          }
          placeholder="Search medical services..."
          style={styles.searchInput}
        />

        {search && (
          <button
            type="button"
            onClick={() => setSearch("")}
            style={styles.clearButton}
          >
            Clear
          </button>
        )}

      </div>

      {/* ======================================================
          RESULT COUNT
      ====================================================== */}

      <div style={styles.resultText}>
        Showing{" "}
        {filteredServices.length} of{" "}
        {serviceData.length} medical services
      </div>

      {/* ======================================================
          SERVICES
      ====================================================== */}

      {filteredServices.length > 0 ? (

        <div style={styles.serviceGrid}>

          {filteredServices.map((service) => (
            <ServiceCard
              key={service.name}
              service={service}
              onClick={() =>
                handleServiceClick(service)
              }
            />
          ))}

        </div>

      ) : (

        <div style={styles.noResults}>

          <div style={styles.noResultsIcon}>
            🔎
          </div>

          <h2>
            No service found
          </h2>

          <p>
            Try searching for another
            medical department.
          </p>

        </div>

      )}

    </div>
  );
}

/* ============================================================
   SERVICE CARD
============================================================ */

function ServiceCard({
  service,
  onClick,
}) {
  return (
    <div
      style={styles.serviceCard}
      onClick={onClick}
      role="button"
      tabIndex={0}
      onKeyDown={(event) => {
        if (
          event.key === "Enter" ||
          event.key === " "
        ) {
          event.preventDefault();
          onClick();
        }
      }}
    >

      {/* IMAGE */}

      <div style={styles.serviceImageWrapper}>

        <img
          src={service.image}
          alt={service.name}
          style={styles.serviceImage}
        />

        <div
          style={styles.serviceImageOverlay}
        />

      </div>

      {/* CONTENT */}

      <div style={styles.serviceContent}>

        <h3 style={styles.serviceName}>
          {service.name}
        </h3>

        <p style={styles.serviceDescription}>
          {service.description}
        </p>

        <div style={styles.serviceLink}>
          Find Hospitals →
        </div>

      </div>

    </div>
  );
}

/* ============================================================
   STYLES
============================================================ */

const styles = {

  page: {
    minHeight: "100vh",
    padding: "50px 7%",
    background: "#f7fbfa",
    boxSizing: "border-box",
  },

  header: {
    maxWidth: "1200px",
    margin: "0 auto 35px",
  },

  backButton: {
    border: "none",
    background: "transparent",
    color: "#159a8c",
    fontSize: "15px",
    fontWeight: "600",
    cursor: "pointer",
    padding: "8px 0",
    marginBottom: "30px",
  },

  sectionLabel: {
    color: "#159a8c",
    fontSize: "13px",
    fontWeight: "700",
    letterSpacing: "1.5px",
    marginBottom: "10px",
  },

  title: {
    margin: "0 0 12px",
    color: "#20312f",
    fontSize: "38px",
    lineHeight: "1.2",
  },

  description: {
    margin: 0,
    color: "#71807d",
    fontSize: "16px",
    lineHeight: "1.6",
    maxWidth: "700px",
  },

  /* SEARCH */

  searchBox: {
    maxWidth: "1200px",
    margin: "0 auto 15px",
    background: "#ffffff",
    border: "1px solid #dfe9e7",
    borderRadius: "12px",
    minHeight: "54px",
    display: "flex",
    alignItems: "center",
    padding: "0 15px",
    boxSizing: "border-box",
  },

  searchIcon: {
    fontSize: "24px",
    color: "#71807d",
    marginRight: "10px",
  },

  searchInput: {
    flex: 1,
    border: "none",
    outline: "none",
    fontSize: "15px",
    color: "#20312f",
    background: "transparent",
  },

  clearButton: {
    border: "none",
    background: "transparent",
    color: "#159a8c",
    fontWeight: "600",
    cursor: "pointer",
  },

  resultText: {
    maxWidth: "1200px",
    margin: "0 auto 25px",
    color: "#71807d",
    fontSize: "14px",
  },

  /* SERVICE GRID */

  serviceGrid: {
    maxWidth: "1200px",
    margin: "0 auto",
    display: "grid",
    gridTemplateColumns:
      "repeat(auto-fit, minmax(280px, 1fr))",
    gap: "22px",
  },

  /* SERVICE CARD */

  serviceCard: {
    background: "#ffffff",
    border: "1px solid #e2ebe9",
    borderRadius: "18px",
    overflow: "hidden",
    cursor: "pointer",
    boxShadow:
      "0 8px 25px rgba(0, 0, 0, 0.04)",
    transition:
      "transform 0.2s ease, box-shadow 0.2s ease",
  },

  serviceImageWrapper: {
    position: "relative",
    width: "100%",
    height: "190px",
    overflow: "hidden",
  },

  serviceImage: {
    width: "100%",
    height: "100%",
    objectFit: "cover",
    display: "block",
  },

  serviceImageOverlay: {
    position: "absolute",
    inset: 0,
    background:
      "linear-gradient(to top, rgba(0,0,0,0.35), transparent)",
  },

  serviceContent: {
    padding: "20px",
  },

  serviceName: {
    margin: "0 0 8px",
    color: "#20312f",
    fontSize: "20px",
  },

  serviceDescription: {
    margin: "0 0 18px",
    color: "#71807d",
    fontSize: "14px",
    lineHeight: "1.5",
  },

  serviceLink: {
    color: "#159a8c",
    fontWeight: "700",
    fontSize: "14px",
  },

  /* NO RESULTS */

  noResults: {
    maxWidth: "600px",
    margin: "60px auto",
    padding: "50px 30px",
    background: "#ffffff",
    border: "1px solid #e2ebe9",
    borderRadius: "18px",
    textAlign: "center",
    boxSizing: "border-box",
  },

  noResultsIcon: {
    fontSize: "42px",
    marginBottom: "15px",
  },
};

export default ServicesPage;