import subprocess
from pathlib import Path
from time import time_ns


class AoCRunner:
    def __init__(self):
        self.test_failed: bool = False
        self.index: int = 0
        self.solutions: list[str] = []
        self.correct_solutions: dict[str, list[str]] = {
            "2026": [
                "Day 01 Part 1: [solution] the three most common IDs multiplied together: 392977760",
                "Day 01 Part 2: [solution] the three least common IDs multiplied together: 93999312",
                "Day 02 Part 1: [solution] distance traveled by the robot with the program: 3529",
                "Day 02 Part 2: [solution] distance traveled by the robot with the rearranged program: 5815",
                "Day 03 Part 1: [solution] the map contains this amount of squares: 345",
                "Day 03 Part 2: [solution] the map contains this amount of (also rotated) squares: 1525",
                "Day 04 Part 1: [solution] the barcodes can be printed in instructions: 8119",
                "Day 04 Part 2: [solution] the single giant barcode can be printed in instructions: 1610",
                "Day 05 Part 1: [solution] the sum of every number reachable in at most three button presses is 26904",
                "Day 05 Part 2: [solution] the sum of every <= 9999 number reachable by any button presses is 43594368",
                "Day 06 Part 1: [solution] ID of the light which is exactly in the middle of the grid: 499",
                "Day 06 Part 2: [solution] the mapped coordinates of the light with ID 2026 is: 45,55",
                "Day 07 Part 1: [solution] the SHOVEL is found at coordinates: 11063,10112",
                "Day 07 Part 2: [solution] the giant X is found at coordinates: 19168,18757",
                "Day 08 Part 1: [solution] the password is: kqrbhfpvqrpfkqrb",
                "Day 08 Part 2: [solution] the new password is: bhffprqvpbhqkfqv",
                "Day 09 Part 1: [solution] the total print time in microseconds for the mainboard is: 8126432078",
                "Day 09 Part 2: [solution] the time in microseconds for the fully repaired mainboard is: 8780638291",
            ],
            "2025": [
                "Day 01 Part 1: [solution] the number of rotations that end in zero are: 1059",
                "Day 01 Part 2: [solution] the number of rotations that end in zero are: 6305",
                "Day 02 Part 1: [solution] result: 20223751480",
                "Day 02 Part 2: [solution] result: 30260171216",
                "Day 03 Part 1: [solution] total joltage: 17244",
                "Day 03 Part 2: [solution] total joltage: 171435596092638",
                "Day 04 Part 1: [solution] accessible rolls: 1437",
                "Day 04 Part 2: [solution] accessible rolls: 8765",
                "Day 05 Part 1: [solution] number of fresh ingredients: 529",
                "Day 05 Part 2: [solution] total number of fresh ingredients in the ranges: 344260049617193",
                "Day 06 Part 1: [solution] the grand total to the individual problems is 5595593539811",
                "Day 06 Part 2: [solution] the grand total to the individual problems is 10153315705125",
                "Day 07 Part 1: [solution] the number of beam splits in the tachyon manifold is: 1579",
                "Day 07 Part 2: [solution] the number of timelines of a single tachyon particle is: 13418215871354",
                "Day 08 Part 1: [solution] the largest 3 circuit sizes multiplied together: 102816",
                "Day 08 Part 2: [solution] the x coordinate of the last to points multiplied together: 100011612",
                "Day 09 Part 1: [solution] largest area of any rectangle: 4754955192",
                "Day 09 Part 2: [solution] largest area of any rectangle using only red and green tiles: 1568849600",
                "Day 10 Part 1: [solution] fewest button presses to configure the indicators: 532",
                "Day 10 Part 2: [solution] fewest button presses to configure the joltage level counters: 18387",
                "Day 11 Part 1: [solution] paths from you to out: 423",
                "Day 11 Part 2: [solution] paths from svr via dac_fft to out: 333657640517376",
                "Day 12 Part 1: [solution] the regions that fit all the listed resents are: 531",
                "Day 12 Part 2: [solution] You have enough stars to [Finish Decorating the North Pole].",
            ],
        }
        self.run()

    def run_part(self, year: str, day: str, part: int) -> None:
        start: int = time_ns()
        result = subprocess.run(
            f"uv run --project tapl-lang tapl-compyler {year}/{day}/part{part}.tim --hurry",
            shell=True,
            capture_output=True,
            text=True,
        )
        duration: int = time_ns() - start
        lines = result.stdout.strip().split("\n")
        solution: str = ""
        for line in lines:
            # show the compiler errors
            if "error:" in line:
                print(line)
            # process the solution line
            if line.startswith("[solution]"):
                time: str = f"{(int(duration//1e9))}.{int((duration//1e6)%1e3):03d}s"
                print(f"Year {year} Day {day} Part {part}: [{time}] {line}")
                solution = f"Day {day} Part {part}: {line}"
        if len(self.correct_solutions[year]) > self.index:
            correct_solution: str = self.correct_solutions[year][self.index]
            if solution != correct_solution:
                self.test_failed = True
                print(f"error verifying solution!")
                print(f"correct solution:    '{correct_solution}'")
                print(f"calculated solution: '{solution}'\n")
        else:
            print(f"no correct solution to verify against for Year {year} Day {day} Part {part}\n")
        self.index += 1

    def run(self):
        for year in ["2026", "2025"]:
            # correct solutions are indexed per year
            self.index = 0
            # Find all day folders in the year directory
            year_path = Path(year)
            day_folders = sorted([d for d in year_path.iterdir() if d.is_dir() and d.name.isdigit()])

            for day_folder in day_folders:
                day: str = day_folder.name
                self.run_part(year, day, 1)
                self.run_part(year, day, 2)

        exit(1 if self.test_failed else 0)


if __name__ == "__main__":
    AoCRunner()
