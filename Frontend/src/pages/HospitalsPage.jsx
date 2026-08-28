import { useEffect, useState } from "react";

/* ============================================================
   HOSPITALS PAGE
============================================================ */

function HospitalsPage({ service, onBack }) {
  const [hospitals, setHospitals] = useState([]);
  const [loading, setLoading] = useState(true);
  const [locationLoading, setLocationLoading] = useState(true);
  const [error, setError] = useState("");

  const [userLocation, setUserLocation] = useState(null);

  const [radius, setRadius] = useState(10);

  /* ============================================================
     GET USER LOCATION
  ============================================================ */

  useEffect(() => {
    getUserLocation();
  }, []);

  function getUserLocation() {
    setLocationLoading(true);
    setLoading(true);
    setError("");

    if (!navigator.geolocation) {
      setLocationLoading(false);
      setLoading(false);
      setError(
        "Location is not supported by this browser."
      );
      return;
    }

    navigator.geolocation.getCurrentPosition(
      async (position) => {
        const latitude = position.coords.latitude;
        const longitude = position.coords.longitude;

        const location = {
          latitude,
          longitude,
        };

        setUserLocation(location);
        setLocationLoading(false);

        await loadHospitals(
          latitude,
          longitude,
          radius
        );
      },

      (error) => {
        console.error(
          "Location error:",
          error
        );

        setLocationLoading(false);
        setLoading(false);

        if (error.code === 1) {
          setError(
            "Location permission was denied. Please allow location access in your browser and try again."
          );
        } else if (error.code === 2) {
          setError(
            "Your location could not be determined. Please check your device location settings."
          );
        } else if (error.code === 3) {
          setError(
            "Location request timed out. Please try again."
          );
        } else {
          setError(
            "Unable to get your current location."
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

  /* ============================================================
     LOAD REAL HOSPITALS
  ============================================================ */

  async function loadHospitals(
    latitude,
    longitude,
    searchRadius = 10
  ) {
    setLoading(true);
    setError("");
    setHospitals([]);

    try {
      let url =
        "http://127.0.0.1:8000/hospitals/nearby";

      const params = new URLSearchParams();

      params.append(
        "latitude",
        latitude
      );

      params.append(
        "longitude",
        longitude
      );

      params.append(
        "radius",
        searchRadius
      );

      if (service && service.trim()) {
        params.append(
          "service",
          service.trim()
        );
      }

      url += `?${params.toString()}`;

      console.log(
        "Searching hospitals:",
        url
      );

      const response = await fetch(url);

      if (!response.ok) {
        let errorMessage =
          `Server returned ${response.status}`;

        try {
          const errorData =
            await response.json();

          if (errorData.detail) {
            errorMessage =
              errorData.detail;
          }
        } catch {
          // Ignore JSON parsing errors
        }

        throw new Error(
          errorMessage
        );
      }

      const data =
        await response.json();

      console.log(
        "Hospital API response:",
        data
      );

      /*
        Backend may return:

        [
          {...},
          {...}
        ]

        OR

        {
          hospitals: [...]
        }
      */

      let results = [];

      if (Array.isArray(data)) {
        results = data;
      } else if (
        Array.isArray(data.hospitals)
      ) {
        results = data.hospitals;
      } else if (
        Array.isArray(data.results)
      ) {
        results = data.results;
      }

      /*
        Remove obvious pharmacy / medical-store
        results from the hospital list.
      */

      const filteredResults =
        results.filter((hospital) => {
          const name = (
            hospital.name || ""
          ).toLowerCase();

          const type = (
            hospital.type ||
            hospital.primaryType ||
            hospital.category ||
            ""
          ).toLowerCase();

          const unwantedWords = [
            "pharmacy",
            "medical store",
            "medicals",
            "medical shop",
            "chemist",
            "drug store",
          ];

          const isUnwanted =
            unwantedWords.some(
              (word) =>
                name.includes(word) ||
                type.includes(word)
            );

          return !isUnwanted;
        });

      setHospitals(
        filteredResults
      );
    } catch (err) {
      console.error(
        "Hospital search error:",
        err
      );

      setError(
        err.message ||
          "Unable to load nearby hospitals."
      );
    } finally {
      setLoading(false);
    }
  }

  /* ============================================================
     SEARCH AGAIN WITH NEW RADIUS
  ============================================================ */

  async function handleRadiusChange(
    newRadius
  ) {
    setRadius(newRadius);

    if (!userLocation) {
      return;
    }

    await loadHospitals(
      userLocation.latitude,
      userLocation.longitude,
      newRadius
    );
  }

  /* ============================================================
     RETRY
  ============================================================ */

  function handleRetry() {
    getUserLocation();
  }

  /* ============================================================
     OPEN CURRENT LOCATION
  ============================================================ */

  function openCurrentLocation() {
    if (!userLocation) {
      return;
    }

    const url =
      `https://www.google.com/maps/search/?api=1&query=` +
      `${userLocation.latitude},${userLocation.longitude}`;

    window.open(
      url,
      "_blank",
      "noopener,noreferrer"
    );
  }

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
          HOSPITALS NEAR YOU
        </div>

        <h1 style={styles.title}>
          {service
            ? `Hospitals for ${service}`
            : "Find Hospitals Near You"}
        </h1>

        <p style={styles.description}>
          {service
            ? `Real hospitals providing ${service} services near your current location.`
            : "Find real hospitals and healthcare facilities near your current location."}
        </p>

        {/* LOCATION STATUS */}

        <div style={styles.locationBar}>

          <div style={styles.locationStatus}>

            <span
              style={
                styles.locationIcon
              }
            >
              📍
            </span>

            <div>
              <strong>
                {locationLoading
                  ? "Getting your location..."
                  : userLocation
                  ? "Your location detected"
                  : "Location unavailable"}
              </strong>

              {userLocation && (
                <div
                  style={
                    styles.coordinates
                  }
                >
                  {userLocation.latitude.toFixed(
                    5
                  )}
                  ,{" "}
                  {userLocation.longitude.toFixed(
                    5
                  )}
                </div>
              )}
            </div>

          </div>

          {userLocation && (
            <button
              type="button"
              onClick={
                openCurrentLocation
              }
              style={
                styles.locationButton
              }
            >
              View My Location
            </button>
          )}

        </div>

        {/* SEARCH RADIUS */}

        {!locationLoading &&
          userLocation &&
          !error && (
            <div style={styles.controls}>

              <div>
                <label
                  style={styles.radiusLabel}
                >
                  Search radius
                </label>

                <select
                  value={radius}
                  onChange={(e) =>
                    handleRadiusChange(
                      Number(
                        e.target.value
                      )
                    )
                  }
                  style={styles.radiusSelect}
                >
                  <option value={2}>
                    Within 2 km
                  </option>

                  <option value={5}>
                    Within 5 km
                  </option>

                  <option value={10}>
                    Within 10 km
                  </option>

                  <option value={20}>
                    Within 20 km
                  </option>

                  <option value={50}>
                    Within 50 km
                  </option>
                </select>
              </div>

              {!loading && (
                <div
                  style={
                    styles.resultCount
                  }
                >
                  {hospitals.length}{" "}
                  hospitals found
                </div>
              )}

            </div>
          )}

      </div>

      {/* ======================================================
          LOCATION / LOADING
      ====================================================== */}

      {(locationLoading ||
        loading) && (
        <div style={styles.messageBox}>

          <div style={styles.messageIcon}>
            🏥
          </div>

          <h2>
            {locationLoading
              ? "Getting your location..."
              : "Finding nearby hospitals..."}
          </h2>

          <p>
            {locationLoading
              ? "Please allow location access when your browser asks."
              : "Searching Google for real hospitals near you."}
          </p>

        </div>
      )}

      {/* ======================================================
          ERROR
      ====================================================== */}

      {!locationLoading &&
        !loading &&
        error && (
          <div style={styles.messageBox}>

            <div style={styles.messageIcon}>
              ⚠️
            </div>

            <h2>
              Unable to find hospitals
            </h2>

            <p style={styles.errorText}>
              {error}
            </p>

            <button
              type="button"
              onClick={handleRetry}
              style={
                styles.primaryButton
              }
            >
              Try Again
            </button>

          </div>
        )}

      {/* ======================================================
          NO RESULTS
      ====================================================== */}

      {!locationLoading &&
        !loading &&
        !error &&
        hospitals.length === 0 && (
          <div style={styles.messageBox}>

            <div style={styles.messageIcon}>
              🔎
            </div>

            <h2>
              No hospitals found
            </h2>

            <p>
              We couldn't find hospitals
              matching your search nearby.
              Try increasing the search
              radius.
            </p>

            <button
              type="button"
              onClick={() =>
                handleRadiusChange(
                  Math.min(
                    radius * 2,
                    50
                  )
                )
              }
              style={
                styles.primaryButton
              }
            >
              Search Wider Area
            </button>

          </div>
        )}

      {/* ======================================================
          HOSPITAL RESULTS
      ====================================================== */}

      {!locationLoading &&
        !loading &&
        !error &&
        hospitals.length > 0 && (
          <div style={styles.hospitalGrid}>

            {hospitals.map(
              (hospital, index) => (
                <HospitalCard
                  key={
                    hospital.id ||
                    hospital.place_id ||
                    hospital.name ||
                    index
                  }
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
   HOSPITAL CARD
============================================================ */

function HospitalCard({
  hospital,
  service,
}) {
  const name =
    hospital.name ||
    hospital.displayName ||
    "Hospital";

  const address =
    hospital.address ||
    hospital.formattedAddress ||
    hospital.location ||
    hospital.city ||
    "";

  const phone =
    hospital.phone ||
    hospital.nationalPhoneNumber ||
    hospital.internationalPhoneNumber ||
    "";

  const rating =
    hospital.rating ??
    hospital.googleRating ??
    hospital.averageRating;

  const reviewCount =
    hospital.userRatingCount ??
    hospital.reviewCount ??
    hospital.reviewsCount;

  const website =
    hospital.website ||
    hospital.websiteUri ||
    hospital.website_url ||
    "";

  const mapsUrl =
    hospital.googleMapsUri ||
    hospital.googleMapsUrl ||
    hospital.mapsUrl ||
    hospital.map_url ||
    "";

  const latitude =
    hospital.latitude ??
    hospital.location?.latitude ??
    hospital.lat;

  const longitude =
    hospital.longitude ??
    hospital.location?.longitude ??
    hospital.lng;

  const distance =
    hospital.distance ??
    hospital.distance_km ??
    hospital.distanceKm;

  const isOpen =
    hospital.openNow ??
    hospital.isOpen ??
    hospital.open_now;

  const businessStatus =
    hospital.businessStatus ||
    hospital.business_status ||
    "";

  /* ==========================================================
     MAP URL
  ========================================================== */

  function openMap() {
    if (mapsUrl) {
      window.open(
        mapsUrl,
        "_blank",
        "noopener,noreferrer"
      );
      return;
    }

    if (
      latitude !== undefined &&
      longitude !== undefined
    ) {
      const url =
        `https://www.google.com/maps/search/?api=1&query=` +
        `${latitude},${longitude}`;

      window.open(
        url,
        "_blank",
        "noopener,noreferrer"
      );

      return;
    }

    const url =
      `https://www.google.com/maps/search/?api=1&query=` +
      encodeURIComponent(name);

    window.open(
      url,
      "_blank",
      "noopener,noreferrer"
    );
  }

  /* ==========================================================
     WEBSITE
  ========================================================== */

  function openWebsite() {
    if (!website) {
      alert(
        "An official website was not provided by Google for this hospital."
      );
      return;
    }

    let finalUrl = website;

    if (
      !finalUrl.startsWith(
        "http://"
      ) &&
      !finalUrl.startsWith(
        "https://"
      )
    ) {
      finalUrl =
        "https://" + finalUrl;
    }

    window.open(
      finalUrl,
      "_blank",
      "noopener,noreferrer"
    );
  }

  return (
    <div style={styles.hospitalCard}>

      {/* ======================================================
          ICON
      ====================================================== */}

      <div style={styles.hospitalIcon}>
        🏥
      </div>

      {/* ======================================================
          CONTENT
      ====================================================== */}

      <div style={styles.hospitalContent}>

        <div
          style={
            styles.nameRow
          }
        >
          <h2
            style={
              styles.hospitalName
            }
          >
            {name}
          </h2>

          {isOpen !==
            undefined &&
            isOpen !== null && (
              <span
                style={{
                  ...styles.statusBadge,
                  ...(isOpen
                    ? styles.openBadge
                    : styles.closedBadge),
                }}
              >
                {isOpen
                  ? "Open"
                  : "Closed"}
              </span>
            )}
        </div>

        {/* ADDRESS */}

        {address && (
          <p
            style={
              styles.hospitalInfo
            }
          >
            📍 {address}
          </p>
        )}

        {/* PHONE */}

        {phone && (
          <p
            style={
              styles.hospitalInfo
            }
          >
            📞{" "}
            <a
              href={`tel:${phone}`}
              style={
                styles.phoneLink
              }
            >
              {phone}
            </a>
          </p>
        )}

        {/* RATING */}

        {rating !==
          undefined &&
          rating !== null && (
            <div
              style={
                styles.ratingRow
              }
            >
              <span>
                ⭐{" "}
                <strong>
                  {Number(
                    rating
                  ).toFixed(1)}
                </strong>
              </span>

              {reviewCount !==
                undefined &&
                reviewCount !==
                  null && (
                  <span
                    style={
                      styles.reviewCount
                    }
                  >
                    ({reviewCount} reviews)
                  </span>
                )}
            </div>
          )}

        {/* DISTANCE */}

        {distance !==
          undefined &&
          distance !== null && (
            <p
              style={
                styles.distance
              }
            >
              📏{" "}
              {typeof distance ===
              "number"
                ? `${distance.toFixed(
                    1
                  )} km away`
                : `${distance} away`}
            </p>
          )}

        {/* BUSINESS STATUS */}

        {businessStatus &&
          !isOpen && (
            <p
              style={
                styles.businessStatus
              }
            >
              {formatBusinessStatus(
                businessStatus
              )}
            </p>
          )}

        {/* SERVICE */}

        {service && (
          <div
            style={
              styles.serviceBadge
            }
          >
            ✓ {service}
          </div>
        )}

        {/* ACTIONS */}

        <div
          style={
            styles.actionRow
          }
        >

          <button
            type="button"
            onClick={openMap}
            style={
              styles.mapButton
            }
          >
            📍 View Location
          </button>

          <button
            type="button"
            onClick={
              openWebsite
            }
            disabled={!website}
            style={{
              ...styles.websiteButton,
              ...(website
                ? {}
                : styles.disabledButton),
            }}
          >
            🌐{" "}
            {website
              ? "Visit Hospital Website"
              : "Website Unavailable"}
          </button>

        </div>

      </div>

    </div>
  );
}


/* ============================================================
   BUSINESS STATUS FORMATTER
============================================================ */

function formatBusinessStatus(
  status
) {
  const formatted =
    status
      .replace(
        "OPERATIONAL",
        "Operational"
      )
      .replace(
        "CLOSED_TEMPORARILY",
        "Temporarily Closed"
      )
      .replace(
        "CLOSED_PERMANENTLY",
        "Permanently Closed"
      );

  return formatted;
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
    maxWidth: "750px",
  },

  locationBar: {
    marginTop: "25px",
    padding: "16px 18px",
    background: "#ffffff",
    border: "1px solid #e2ebe9",
    borderRadius: "14px",
    display: "flex",
    alignItems: "center",
    justifyContent: "space-between",
    gap: "15px",
    flexWrap: "wrap",
    boxShadow:
      "0 5px 20px rgba(0, 0, 0, 0.03)",
  },

  locationStatus: {
    display: "flex",
    alignItems: "center",
    gap: "12px",
    color: "#20312f",
    fontSize: "14px",
  },

  locationIcon: {
    width: "40px",
    height: "40px",
    borderRadius: "10px",
    background: "#e8f7f4",
    display: "flex",
    alignItems: "center",
    justifyContent: "center",
    fontSize: "20px",
  },

  coordinates: {
    marginTop: "3px",
    color: "#71807d",
    fontSize: "12px",
  },

  locationButton: {
    border: "1px solid #159a8c",
    background: "#ffffff",
    color: "#159a8c",
    borderRadius: "9px",
    padding: "9px 14px",
    fontSize: "13px",
    fontWeight: "600",
    cursor: "pointer",
  },

  controls: {
    marginTop: "20px",
    display: "flex",
    alignItems: "end",
    justifyContent: "space-between",
    gap: "20px",
    flexWrap: "wrap",
  },

  radiusLabel: {
    display: "block",
    marginBottom: "7px",
    color: "#20312f",
    fontSize: "13px",
    fontWeight: "600",
  },

  radiusSelect: {
    padding: "10px 14px",
    borderRadius: "9px",
    border: "1px solid #d6e4e1",
    background: "#ffffff",
    color: "#20312f",
    fontSize: "14px",
    cursor: "pointer",
    outline: "none",
  },

  resultCount: {
    color: "#71807d",
    fontSize: "14px",
    fontWeight: "600",
  },

  hospitalGrid: {
    maxWidth: "1200px",
    margin: "0 auto",
    display: "grid",
    gridTemplateColumns:
      "repeat(auto-fit, minmax(400px, 1fr))",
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

  nameRow: {
    display: "flex",
    alignItems: "flex-start",
    gap: "10px",
    flexWrap: "wrap",
  },

  hospitalName: {
    margin: "0 0 8px",
    color: "#20312f",
    fontSize: "19px",
    lineHeight: "1.35",
  },

  hospitalInfo: {
    margin: "7px 0",
    color: "#71807d",
    fontSize: "14px",
    lineHeight: "1.5",
  },

  phoneLink: {
    color: "#71807d",
    textDecoration: "none",
  },

  ratingRow: {
    display: "flex",
    alignItems: "center",
    gap: "7px",
    marginTop: "8px",
    color: "#20312f",
    fontSize: "14px",
  },

  reviewCount: {
    color: "#899592",
    fontSize: "13px",
  },

  distance: {
    margin: "8px 0",
    color: "#159a8c",
    fontSize: "13px",
    fontWeight: "600",
  },

  businessStatus: {
    margin: "8px 0",
    color: "#71807d",
    fontSize: "13px",
  },

  statusBadge: {
    padding: "4px 8px",
    borderRadius: "20px",
    fontSize: "11px",
    fontWeight: "700",
  },

  openBadge: {
    background: "#e8f7f4",
    color: "#159a8c",
  },

  closedBadge: {
    background: "#fcecec",
    color: "#c25b5b",
  },

  serviceBadge: {
    display: "inline-block",
    marginTop: "9px",
    padding: "6px 10px",
    borderRadius: "20px",
    background: "#e8f7f4",
    color: "#159a8c",
    fontSize: "12px",
    fontWeight: "600",
  },

  actionRow: {
    display: "flex",
    gap: "10px",
    flexWrap: "wrap",
    marginTop: "18px",
  },

  mapButton: {
    border: "none",
    background: "#159a8c",
    color: "#ffffff",
    borderRadius: "9px",
    padding: "10px 14px",
    fontWeight: "600",
    fontSize: "12px",
    cursor: "pointer",
  },

  websiteButton: {
    border: "1px solid #159a8c",
    background: "#ffffff",
    color: "#159a8c",
    borderRadius: "9px",
    padding: "9px 14px",
    fontWeight: "600",
    fontSize: "12px",
    cursor: "pointer",
  },

  disabledButton: {
    borderColor: "#d8e1df",
    color: "#9aa7a4",
    cursor: "not-allowed",
    background: "#f7f9f8",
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

  errorText: {
    color: "#71807d",
    lineHeight: "1.6",
    wordBreak: "break-word",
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