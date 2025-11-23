if __name__ == "__main__":
    workouts = []

    workouts = add_workout_func(workouts, "Push-up", 30)
    workouts = add_workout_func(workouts, "Jogging", 45)
    workouts = add_workout_func(workouts, "Squat", 20)

    print("Data Workout:")
    print(view_workouts_func(workouts))

    workouts = delete_workout_func(workouts, "Push-up")
    print("\nSetelah Menghapus 'Push-up':")
    print(view_workouts_func(workouts))

    workouts = clear_workouts_func(workouts)
    print("\nSetelah Menghapus Semua Data:")
    print(view_workouts_func(workouts))
