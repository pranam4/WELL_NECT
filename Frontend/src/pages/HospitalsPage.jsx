import { useEffect, useState } from "react";

/* ============================================================
   HOSPITALS PAGE
   Real nearby hospitals using OpenStreetMap
============================================================ */

function HospitalsPage({ service, onBack }) {
  const [hospitals, setHospitals] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [locationStatus, setLocationStatus] = useState(
    "Getting your location..."
  );

  useEffect(() => {
    async function loadHospitals() {
      setLoading(true);
      setError("");
      setHospitals([]);
      setLocationStatus("Getting your location...");

      try {
        /* ======================================================
           STEP 1: GET USER LOCATION
        ====================================================== */

        if (!navigator.geolocation) {
          throw new Error(
            "Your browser does not support location services."
          );
        }

        const position = await getCurrentLocation();

        const latitude = position.coords.latitude;
        const longitude = position.coords.longitude;

        setLocationStatus("Searching nearby hospitals...");

        /* ======================================================
           STEP 2: SEARCH REAL HOSPITALS
           OpenStreetMap / Overpass API
        ====================================================== */

        const radius = 10000; // 10 km

        const query = `
          [out:json][timeout:25];
          (
            node["amenity"="hospital"](around:${radius},${latitude},${longitude});
            way["amenity"="hospital"](around:${radius},${latitude},${longitude});
            relation["amenity"="hospital"](around:${radius},${latitude},${longitude});
          );
          out center tags;
        `;

        const response = await fetch(
          "https://overpass-api.de/api/interpreter",
          {
            method: "POST",
            headers: {
              "Content-Type": "application/x-www-form-urlencoded",
            },
            body: `data=${encodeURIComponent(query)}`,
          }
        );

        if (!response.ok) {
          throw new Error(
            `Hospital search returned ${response.status}`
          );
        }

        const data = await response.json();

        /* ======================================================
           STEP 3: CONVERT OSM RESULTS
        ====================================================== */

        const results = (data.elements || [])
          .map((hospital) => {
            const hospitalLatitude =
              hospital.lat ??
              hospital.center?.lat;

            const hospitalLongitude =
              hospital.lon ??
              hospital.center?.lon;

            if (
              hospitalLatitude === undefined ||
              hospitalLongitude === undefined
            ) {
              return null;
            }

            const tags = hospital.tags || {};

            const distance = calculateDistance(
              latitude,
              longitude,
              hospitalLatitude,
              hospitalLongitude
            );

            return {
              id: `${hospital.type}-${hospital.id}`,

              name:
                tags.name ||
                tags["name:en"] ||
                "Hospital",

              latitude: hospitalLatitude,
              longitude: hospitalLongitude,

              address: buildAddress(tags),

              phone:
                tags.phone ||
                tags["contact:phone"] ||
                "",

              website:
                tags.website ||
                tags["contact:website"] ||
                "",

              openingHours:
                tags.opening_hours || "",

              emergency:
                tags.emergency === "yes",

              distance,
            };
          })
          .filter(Boolean)
          .sort(
            (a, b) =>
              a.distance - b.distance
          );

        setHospitals(results);
        setLocationStatus(
          `Found ${results.length} hospitals within 10 km`
        );

        if (results.length === 0) {
          setError(
            "No hospitals were found near your current location."
          );
        }
      } catch (err) {
        console.error(
          "Real hospital search error:",
          err
        );

        if (
          err.message ===
          "Location permission was denied."
        ) {
          setError(
            "Location permission was denied. Please allow location access and try again."
          );
        } else if (
          err.message ===
          "Location information is unavailable."
        ) {
          setError(
            "Your location could not be determined. Please check your device location settings."
          );
        } else if (
          err.message ===
          "Location request timed out."
        ) {
          setError(
            "Getting your location took too long. Please try again."
          );
        } else {
          setError(
            "Unable to find nearby hospitals. Please check your internet connection and try again."
          );
        }
      } finally {
        setLoading(false);
      }
    }

    loadHospitals();
  }, [service]);

  /* ============================================================
     RENDER
  ============================================================ */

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
          ← Back
        </button>

        <div style={styles.label}>
          REAL HOSPITALS NEAR YOU
        </div>

        <h1 style={styles.title}>
          {service
            ? `Hospitals for ${service}`
            : "Find Hospitals Near You"}
        </h1>

        <p style={styles.description}>
          {service
            ? `Real hospitals near your current location that are listed on OpenStreetMap.`
            : "Find real hospitals near your current location."}
        </p>

        {/* LOCATION STATUS */}

        {!error && (
          <div style={styles.locationStatus}>
            📍 {locationStatus}
          </div>
        )}

      </div>

      {/* ======================================================
         LOADING
      ====================================================== */}

      {loading && (
        <div style={styles.messageBox}>

          <div style={styles.messageIcon}>
            📍
          </div>

          <h2>
            Finding hospitals near you...
          </h2>

          <p>
            Please allow location access while we
            search for real hospitals nearby.
          </p>

        </div>
      )}

      {/* ======================================================
         ERROR
      ====================================================== */}

      {!loading && error && (
        <div style={styles.messageBox}>

          <div style={styles.messageIcon}>
            ⚠️
          </div>

          <h2>
            Unable to find hospitals
          </h2>

          <p>
            {error}
          </p>

          <button
            type="button"
            onClick={onBack}
            style={styles.primaryButton}
          >
            Go Back
          </button>

        </div>
      )}

      {/* ======================================================
         NO HOSPITALS
      ====================================================== */}

      {!loading &&
        !error &&
        hospitals.length === 0 && (
          <div style={styles.messageBox}>

            <div style={styles.messageIcon}>
              🏥
            </div>

            <h2>
              No hospitals found
            </h2>

            <p>
              We couldn't find any hospitals within
              10 km of your current location.
            </p>

            <button
              type="button"
              onClick={onBack}
              style={styles.primaryButton}
            >
              Choose Another Service
            </button>

          </div>
        )}

      {/* ======================================================
         HOSPITAL LIST
      ====================================================== */}

      {!loading &&
        !error &&
        hospitals.length > 0 && (

          <div style={styles.hospitalGrid}>

            {hospitals.map(
              (hospital) => (

                <HospitalCard
                  key={hospital.id}
                  hospital={hospital}
                  service={service}
                />

              )
            )}

          </div>

        )}

    </div>
  );
}


/* ============================================================
   GET CURRENT LOCATION
============================================================ */

function getCurrentLocation() {
  return new Promise(
    (resolve, reject) => {

      navigator.geolocation.getCurrentPosition(
        resolve,
        (error) => {

          if (
            error.code ===
            error.PERMISSION_DENIED
          ) {
            reject(
              new Error(
                "Location permission was denied."
              )
            );
          } else if (
            error.code ===
            error.POSITION_UNAVAILABLE
          ) {
            reject(
              new Error(
                "Location information is unavailable."
              )
            );
          } else if (
            error.code ===
            error.TIMEOUT
          ) {
            reject(
              new Error(
                "Location request timed out."
              )
            );
          } else {
            reject(
              new Error(
                "Unable to get location."
              )
            );
          }
        },
        {
          enableHighAccuracy: true,
          timeout: 15000,
          maximumAge: 300000,
        }
      );

    }
  );
}


/* ============================================================
   DISTANCE CALCULATION
   Returns distance in kilometers
============================================================ */

function calculateDistance(
  latitude1,
  longitude1,
  latitude2,
  longitude2
) {
  const earthRadius = 6371;

  const latDifference =
    toRadians(latitude2 - latitude1);

  const longitudeDifference =
    toRadians(
      longitude2 - longitude1
    );

  const a =
    Math.sin(
      latDifference / 2
    ) *
      Math.sin(
        latDifference / 2
      ) +
    Math.cos(
      toRadians(latitude1)
    ) *
      Math.cos(
        toRadians(latitude2)
      ) *
      Math.sin(
        longitudeDifference / 2
      ) *
      Math.sin(
        longitudeDifference / 2
      );

  const c =
    2 *
    Math.atan2(
      Math.sqrt(a),
      Math.sqrt(1 - a)
    );

  return earthRadius * c;
}


/* ============================================================
   DEGREES → RADIANS
============================================================ */

function toRadians(value) {
  return (
    (value * Math.PI) / 180
  );
}


/* ============================================================
   BUILD ADDRESS
============================================================ */

function buildAddress(tags) {
  const parts = [];

  if (tags["addr:housenumber"]) {
    parts.push(
      tags["addr:housenumber"]
    );
  }

  if (tags["addr:street"]) {
    parts.push(
      tags["addr:street"]
    );
  }

  if (tags["addr:suburb"]) {
    parts.push(
      tags["addr:suburb"]
    );
  }

  if (tags["addr:city"]) {
    parts.push(
      tags["addr:city"]
    );
  }

  if (tags["addr:state"]) {
    parts.push(
      tags["addr:state"]
    );
  }

  if (tags["addr:postcode"]) {
    parts.push(
      tags["addr:postcode"]
    );
  }

  if (parts.length > 0) {
    return parts.join(", ");
  }

  return "Address not available";
}


/* ============================================================
   HOSPITAL CARD
============================================================ */

function HospitalCard({
  hospital,
  service,
}) {
  return (
    <div style={styles.hospitalCard}>

      {/* ICON */}

      <div style={styles.hospitalIcon}>
        🏥
      </div>

      {/* INFORMATION */}

      <div style={styles.hospitalContent}>

        <h2 style={styles.hospitalName}>
          {hospital.name}
        </h2>

        {/* DISTANCE */}

        <div style={styles.distance}>
          📍{" "}
          {hospital.distance.toFixed(1)} km
          away
        </div>

        {/* ADDRESS */}

        <p style={styles.hospitalInfo}>
          📍 {hospital.address}
        </p>

        {/* PHONE */}

        {hospital.phone && (
          <p style={styles.hospitalInfo}>
            📞{" "}
            <a
              href={`tel:${hospital.phone}`}
              style={styles.phoneLink}
            >
              {hospital.phone}
            </a>
          </p>
        )}

        {/* OPENING HOURS */}

        {hospital.openingHours && (
          <p style={styles.hospitalInfo}>
            🕐{" "}
            {hospital.openingHours}
          </p>
        )}

        {/* EMERGENCY */}

        {hospital.emergency && (
          <div style={styles.emergencyBadge}>
            🚨 Emergency Services
          </div>
        )}

        {/* SERVICE */}

        {service && (
          <div style={styles.serviceBadge}>
            ✓ {service}
          </div>
        )}

        {/* WEBSITE */}

        {hospital.website && (
          <a
            href={hospital.website}
            target="_blank"
            rel="noopener noreferrer"
            style={styles.websiteLink}
          >
            Visit Hospital Website →
          </a>
        )}

      </div>

      {/* ACTION */}

      <div style={styles.hospitalAction}>

        <button
          type="button"
          onClick={() => {

            const url =
              "https://www.google.com/maps/search/?api=1&query=" +
              `${hospital.latitude},${hospital.longitude}`;

            window.open(
              url,
              "_blank",
              "noopener,noreferrer"
            );

          }}
          style={styles.mapButton}
        >
          View Location →
        </button>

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
    margin: "0 auto 40px",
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

  label: {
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

  locationStatus: {
    display: "inline-block",
    marginTop: "18px",
    padding: "9px 13px",
    borderRadius: "20px",
    background: "#e8f7f4",
    color: "#159a8c",
    fontSize: "13px",
    fontWeight: "600",
  },

  hospitalGrid: {
    maxWidth: "1200px",
    margin: "0 auto",
    display: "grid",
    gridTemplateColumns:
      "repeat(auto-fit, minmax(320px, 1fr))",
    gap: "20px",
  },

  hospitalCard: {
    display: "flex",
    alignItems: "flex-start",
    gap: "18px",
    background: "#ffffff",
    border: "1px solid #e2ebe9",
    borderRadius: "18px",
    padding: "24px",
    boxSizing: "border-box",
    boxShadow:
      "0 8px 25px rgba(0, 0, 0, 0.04)",
  },

  hospitalIcon: {
    width: "55px",
    height: "55px",
    minWidth: "55px",
    borderRadius: "14px",
    background: "#e8f7f4",
    display: "flex",
    alignItems: "center",
    justifyContent: "center",
    fontSize: "26px",
  },

  hospitalContent: {
    flex: 1,
    minWidth: 0,
  },

  hospitalName: {
    margin: "0 0 8px",
    color: "#20312f",
    fontSize: "19px",
    lineHeight: "1.3",
  },

  distance: {
    display: "inline-block",
    marginBottom: "8px",
    color: "#159a8c",
    fontSize: "13px",
    fontWeight: "700",
  },

  hospitalInfo: {
    margin: "6px 0",
    color: "#71807d",
    fontSize: "14px",
    lineHeight: "1.5",
  },

  phoneLink: {
    color: "#71807d",
    textDecoration: "none",
  },

  serviceBadge: {
    display: "inline-block",
    marginTop: "10px",
    marginRight: "6px",
    padding: "6px 10px",
    borderRadius: "20px",
    background: "#e8f7f4",
    color: "#159a8c",
    fontSize: "12px",
    fontWeight: "600",
  },

  emergencyBadge: {
    display: "inline-block",
    marginTop: "10px",
    padding: "6px 10px",
    borderRadius: "20px",
    background: "#fff2e8",
    color: "#c45b20",
    fontSize: "12px",
    fontWeight: "600",
  },

  websiteLink: {
    display: "block",
    marginTop: "12px",
    color: "#159a8c",
    fontSize: "13px",
    fontWeight: "600",
    textDecoration: "none",
  },

  hospitalAction: {
    display: "flex",
    alignItems: "center",
  },

  mapButton: {
    border: "none",
    background: "transparent",
    color: "#159a8c",
    fontWeight: "600",
    fontSize: "13px",
    cursor: "pointer",
    whiteSpace: "nowrap",
  },

  messageBox: {
    maxWidth: "600px",
    margin: "60px auto",
    padding: "55px 30px",
    background: "#ffffff",
    border: "1px solid #e2ebe9",
    borderRadius: "18px",
    textAlign: "center",
    boxSizing: "border-box",
  },

  messageIcon: {
    fontSize: "42px",
    marginBottom: "15px",
  },

  primaryButton: {
    marginTop: "20px",
    padding: "12px 20px",
    border: "none",
    borderRadius: "10px",
    background: "#159a8c",
    color: "#ffffff",
    fontWeight: "600",
    cursor: "pointer",
  },
};

export default HospitalsPage;