VIDEO_RACE_START = 14 * 60 + 50  # 14:50

def video_to_race_seconds(video_time):

    if video_time < VIDEO_RACE_START:
        return 0

    return int(video_time - VIDEO_RACE_START)


if __name__ == "__main__":

    test_video_time = 15 * 60 + 20

    race_time = video_to_race_seconds(
        test_video_time
    )

    print("Race elapsed:", race_time, "seconds")
