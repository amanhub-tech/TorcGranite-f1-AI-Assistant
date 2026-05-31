import React, { useEffect, useState } from "react";
import axios from "axios";
import "./App.css";

function App() {

const [question, setQuestion] = useState("");
const [answer, setAnswer] = useState("System Ready");
const [responseTime, setResponseTime] = useState("");
const [isPlaying, setIsPlaying] = useState(false);

useEffect(() => {

const video =
  document.getElementById(
    "raceVideo"
  );

if (!video) return;

const handleLoaded = () => {

  video.currentTime =
    (14 * 60) + 50;

};

video.addEventListener(
  "loadedmetadata",
  handleLoaded
);

return () => {

  video.removeEventListener(
    "loadedmetadata",
    handleLoaded
  );

};

}, []);

const startLiveRace = () => {

  const video =
    document.getElementById(
      "raceVideo"
    );

  if (!video) return;

  if (video.paused) {

    if (video.currentTime < 890) {

      video.currentTime =
        (14 * 60) + 50;

    }

    video.play();

    setIsPlaying(true);

  } else {

    video.pause();

    setIsPlaying(false);

  }

};
const askAI = async (
customQuestion = null
) => {

try {

  const video =
    document.getElementById(
      "raceVideo"
    );

  const videoTime =
    Math.floor(
      video.currentTime
    );

  const finalQuestion =
    customQuestion ||
    question;

  const response =
    await axios.get(
      "http://127.0.0.1:8000/video_ask",
      {
        params: {
          video_time: videoTime,
          question: finalQuestion
        }
      }
    );

  setAnswer(
    response.data.answer
  );

  setResponseTime(
    new Date().toLocaleTimeString()
  );

} catch (error) {

  console.error(error);

  setAnswer(
    "Backend connection error"
  );

}

};

const startVoiceRecognition =
() => {

  const SpeechRecognition =
    window.SpeechRecognition ||
    window.webkitSpeechRecognition;

  if (
    !SpeechRecognition
  ) {

    alert(
      "Speech Recognition not supported."
    );

    return;

  }

  const recognition =
    new SpeechRecognition();

  recognition.lang =
    "en-US";

  const video =
    document.getElementById(
      "raceVideo"
    );

  if (video) {

    video.volume = 0.2;

  }

  recognition.start();

  recognition.onresult =
    (event) => {

      const transcript =
        event.results[0][0]
          .transcript;

      setQuestion(
        transcript
      );

      askAI(
        transcript
      );

    };

  recognition.onend =
    () => {

      if (video) {

        video.volume = 1.0;

      }

    };

};

return (

<div className="app">

<h1>
  F1 AI Assistant
</h1>

<div
  style={{
    display: "flex",
    justifyContent: "space-between",
    alignItems: "center"
  }}
>

  <h3
    style={{
      margin: 0
    }}
  >
    IBM Granite + FastF1
  </h3>

  <button
    onClick={startLiveRace}
    style={{
      padding: "12px 20px",
      fontSize: "18px",
      fontWeight: "bold",
      backgroundColor: "#d9534f",
      color: "white",
      border: "none",
      borderRadius: "8px",
      cursor: "pointer"
    }}
  >
    {
      isPlaying
        ? "⏸ Pause Live Race"
        : "▶ Start Live Race"
    }
  </button>

</div>

<video
  id="raceVideo"
    controls
    style={{
      width: "100%",
      maxWidth: "1200px",
      borderRadius: "12px"
    }}
  >
    <source
      src="/race.mp4"
      type="video/mp4"
    />
  </video>

  <div
    style={{
      marginTop: "20px"
    }}
  >

    <input
      value={question}
      onChange={(e) =>
        setQuestion(
          e.target.value
        )
      }
      onKeyDown={(e) => {

        if (
          e.key === "Enter"
        ) {

          askAI();

        }

      }}
      placeholder="Ask a race question..."
      style={{
        width: "70%",
        padding: "12px",
        fontSize: "18px"
      }}
    />

    <button
      onClick={askAI}
      style={{
        marginLeft: "10px",
        padding: "12px"
      }}
    >
      Ask AI
    </button>

    <button
      onClick={
        startVoiceRecognition
      }
      style={{
        marginLeft: "10px",
        padding: "12px"
      }}
    >
      🎤 Voice
    </button>

  </div>

  <div
    style={{
      marginTop: "25px",
      padding: "20px",
      border: "1px solid #444",
      borderRadius: "10px"
    }}
  >

    <h2>
      AI Response
    </h2>

    <p>
      {answer}
    </p>

    <small>
      Generated at:
      {" "}
      {responseTime}
    </small>

    <br />
    <br />

    <small>
      ⚠ AI analysis may occasionally
      be inaccurate. Verify critical
      race information independently.
    </small>

  </div>

</div>

);

}

export default App;
