# F1 AI Assistant – IBM Granite + FastF1

## Overview

F1 AI Assistant is an interactive racing intelligence system that combines IBM Granite, FastF1 race data, and synchronized Formula 1 race video to provide real-time race insights through natural language queries.

The project allows users to watch a race video and ask questions about race position, lap progress, and race events using both text and voice commands.

---

## Problem Statement

Formula 1 races generate large amounts of information that can be difficult for viewers to interpret in real time.

Fans often want instant answers about race position, race progress, and driver performance without manually searching through race data.

This project makes race information accessible through an AI-powered conversational assistant.

---

## Solution

The system synchronizes Formula 1 race video playback with race-state data and uses IBM Granite to answer racing-related questions.

Users can interact through:

* Text questions
* Voice commands
* Real-time race playback

The assistant maps video time to race state and provides contextual AI-generated responses.

---

## Technical Architecture

Race Video (MP4)

↓

Video Synchronization Engine

↓

FastF1 Race Data

↓

Race State Engine

↓

IBM Granite (Ollama)

↓

Natural Language Response

---

## Technologies Used

### IBM Technology

* IBM Granite

### Backend

* Python
* FastAPI
* Ollama
* JSON Race Dataset

### Frontend

* React
* Axios

### Infrastructure

* Docker
* Docker Compose

---

## Features

* Race video synchronization
* Real-time race-state lookup
* IBM Granite AI integration
* Voice-enabled interaction
* Dockerized deployment
* Natural language race analysis

---

## Setup

### Clone Repository

```bash
git clone <repository-url>
cd TorcGranite-AI
```

### Install IBM Granite

```bash
ollama pull granite3.3:8b
```

### Download Race Video

The race video used for synchronization is available at:

https://drive.google.com/file/d/1BlEXw6PhgGemIBewLrYpJXn4KkKdJNtK/view?usp=sharing

After downloading, place the file here:

```text
frontend/public/race.mp4
```

Important:

The synchronization dataset included in this repository is calibrated specifically for this race recording. Using a different video may result in incorrect race synchronization.

### Start Application

```bash
docker compose up -d
```

Frontend:

```text
http://localhost:3000
```

Backend:

```text
http://localhost:8000
```

---

## Example Questions

* Who is leading the race?
* What lap is currently running?
* Who is in the top five?
* What is happening right now?
* Who is likely to win?

---

## Challenge Extension

The original racing challenge focused on AI within a racing environment.

This project extends that concept beyond simulation by applying AI-powered analysis to real Formula 1 race footage using IBM Granite, FastF1 race data, and synchronized video playback.

The result is an interactive racing assistant capable of understanding race context and answering user questions in natural language.

---

## Future Improvements

* Live telemetry integration
* Live race data APIs
* WebSocket streaming
* Strategy prediction
* Driver performance analytics
* Multi-race support

---

## Demo

A 3-minute demonstration video accompanies this submission and showcases:

* System architecture
* IBM Granite integration
* Race synchronization
* Voice interaction
* Real-time AI responses

---

## Author

IBM SkillsBuild AI Racing Challenge Submission

F1 AI Assistant – IBM Granite + FastF1
