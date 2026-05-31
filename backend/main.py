from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from services.race_state_engine import get_lap_state
from services.granite_engine import ask_granite
from services.video_sync import video_to_race_seconds
from services.race_time_engine import get_nearest_lap

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():

    return {
        "status": "ok",
        "service": "F1 AI Assistant"
    }


@app.get("/ask")
def ask(lap: int, question: str):

    state = get_lap_state(lap)

    if not state:

        return {
            "error": "lap not found"
        }

    q = question.lower()

    if "lead" in q or "leader" in q:

        leader = state["leaderboard"][0]["driver"]

        return {
            "lap": lap,
            "answer":
            f"{leader} is currently leading the race on lap {lap}."
        }

    if "top 5" in q:

        return {
            "lap": lap,
            "answer": state["leaderboard"][:5]
        }

    if (
        "position" in q
        or "standings" in q
    ):

        return {
            "lap": lap,
            "answer": state["leaderboard"]
        }

    answer = ask_granite(
        question,
        str(state)
    )

    return {
        "lap": lap,
        "answer": answer
    }


@app.get("/video_ask")
def video_ask(video_time: int, question: str):

    race_seconds = video_to_race_seconds(
        video_time
    )

    lap = get_nearest_lap(
        race_seconds
    )

    state = get_lap_state(
        lap
    )

    if not state:

        return {
            "error": "race state not found"
        }

    q = question.lower()

    total_laps = 68

    leaderboard = state.get(
        "leaderboard",
        []
    )

    leader = "Unknown"

    if leaderboard:

        leader = leaderboard[0]["driver"]

    if (
        "winner" in q
        or "who won" in q
        or "who will win" in q
    ):

        if lap < total_laps:

            return {
                "video_time": video_time,
                "race_seconds": race_seconds,
                "lap": lap,
                "answer":
                f"The race is still in progress. "
                f"{leader} currently leads on lap "
                f"{lap} of {total_laps}. "
                f"The final winner is not known yet."
            }

    if (
        "predict" in q
        or "future" in q
        or "next crash" in q
        or "rain" in q
        or "safety car" in q
    ):

        return {
            "video_time": video_time,
            "race_seconds": race_seconds,
            "lap": lap,
            "answer":
            "I can analyze the current race state, "
            "but I cannot predict future events "
            "that are not present in the data."
        }

    if "lead" in q or "leader" in q:

        return {
            "video_time": video_time,
            "race_seconds": race_seconds,
            "lap": lap,
            "answer":
            f"{leader} is currently leading the race "
            f"on lap {lap}."
        }

    if "top 5" in q:

        return {
            "video_time": video_time,
            "race_seconds": race_seconds,
            "lap": lap,
            "answer": leaderboard[:5]
        }

    if (
        "position" in q
        or "standings" in q
        or "order" in q
    ):

        return {
            "video_time": video_time,
            "race_seconds": race_seconds,
            "lap": lap,
            "answer": leaderboard
        }

    answer = ask_granite(
        question,
        str(state)
    )

    return {
        "video_time": video_time,
        "race_seconds": race_seconds,
        "lap": lap,
        "answer": answer
    }
