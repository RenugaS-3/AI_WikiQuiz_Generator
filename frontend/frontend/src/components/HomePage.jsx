import React from "react";

export default function HomePage({ onStart }) {
  return (
    <div style={styles.heroContainer}>
      <div style={styles.left}>
        <h1 style={styles.title}>
          Generate <span style={styles.highlight}>quizzes</span> instantly with AI
        </h1>

        <p style={styles.subtitle}>
          Create high-quality quizzes from Wikipedia URLs in 1 click.
        </p>

        <button style={styles.startBtn} onClick={onStart}>
          Start Generating →
        </button>
      </div>

      <div style={styles.right}>
        <img
          src="https://cdni.iconscout.com/illustration/premium/thumb/online-test-6854365-5606584.png"
          alt="AI Quiz Illustration"
          style={styles.image}
        />
      </div>
    </div>
  );
}

const styles = {
  heroContainer: {
  display: "flex",
  justifyContent: "space-between",
  alignItems: "center",
  maxWidth: "1000px",
  margin: "40px auto",
  padding: "20px",
  flexWrap: "wrap",     // <-- Fix mobile overflow
  gap: "30px",
  textAlign: "left",
},


  left: { maxWidth: "50%" },
  title: {
    fontSize: "42px",
    fontWeight: "bold",
    lineHeight: "1.2",
  },
  highlight: {
    color: "#3b82f6",
  },
  subtitle: {
    marginTop: "10px",
    fontSize: "18px",
    opacity: 0.8,
  },
  startBtn: {
    marginTop: "20px",
    padding: "14px 24px",
    background: "#3b82f6",
    color: "white",
    border: "none",
    borderRadius: "10px",
    fontSize: "18px",
    cursor: "pointer",
  },
  right: { maxWidth: "45%" },
  image: { width: "100%" }
};
