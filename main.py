import json
from datetime import datetime
from pathlib import Path
from typing import Optional

DATA_FILE = Path("cafes_and_restaurants.json")


def load_places() -> list[dict]:
    if not DATA_FILE.exists():
        return []
    with DATA_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)


def save_places(places: list[dict]) -> None:
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(places, file, ensure_ascii=False, indent=2)


def add_place() -> None:
    places = load_places()

    name = input("Name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    category = input("Category (cafe/restaurant/bar/other): ").strip()
    city = input("City: ").strip()
    country = input("Country: ").strip()
    address = input("Address: ").strip()
    latitude = input("Latitude (optional): ").strip()
    longitude = input("Longitude (optional): ").strip()
    tags = input("Tags, separated by commas: ").strip()
    notes = input("Notes: ").strip()
    rating = input("Rating out of 5 (optional): ").strip()

    place = {
        "name": name,
        "category": category,
        "city": city,
        "country": country,
        "address": address,
        "latitude": float(latitude) if latitude else None,
        "longitude": float(longitude) if longitude else None,
        "tags": [tag.strip() for tag in tags.split(",") if tag.strip()],
        "notes": notes,
        "rating": float(rating) if rating else None,
        "visited": False,
        "created_at": datetime.now().isoformat(),
    }

    places.append(place)
    save_places(places)
    print(f"Saved '{name}'.")


def list_places() -> None:
    places = load_places()
    if not places:
        print("No places saved yet.")
        return

    country = input("Filter by country (leave blank for all): ").strip().lower()
    city = input("Filter by city (leave blank for all): ").strip().lower()
    category = input("Filter by category (leave blank for all): ").strip().lower()

    filtered = [
        place
        for place in places
        if (not country or place["country"].lower() == country)
        and (not city or place["city"].lower() == city)
        and (not category or place["category"].lower() == category)
    ]

    if not filtered:
        print("No matching places found.")
        return

    for index, place in enumerate(filtered, start=1):
        print(f"\n{index}. {place['name']}")
        print(f"   Location: {place['city']}, {place['country']}")
        print(f"   Category: {place['category'] or 'Not set'}")
        if place["address"]:
            print(f"   Address: {place['address']}")
        if place["tags"]:
            print(f"   Tags: {', '.join(place['tags'])}")
        if place["rating"] is not None:
            print(f"   Rating: {place['rating']}/5")
        print(f"   Visited: {'Yes' if place['visited'] else 'No'}")
        if place["notes"]:
            print(f"   Notes: {place['notes']}")


def search_places() -> None:
    query = input("Search: ").strip().lower()
    if not query:
        return

    places = load_places()
    matches = []

    for place in places:
        searchable_text = " ".join(
            [
                place["name"],
                place["category"],
                place["city"],
                place["country"],
                place["address"],
                place["notes"],
                " ".join(place["tags"]),
            ]
        ).lower()

        if query in searchable_text:
            matches.append(place)

    if not matches:
        print("No places found.")
        return

    for place in matches:
        print(f"- {place['name']} ({place['city']}, {place['country']})")


def mark_visited() -> None:
    places = load_places()
    if not places:
        print("No places saved yet.")
        return

    name = input("Enter the exact place name: ").strip().lower()
    for place in places:
        if place["name"].lower() == name:
            place["visited"] = True
            rating = input("Rate it out of 5 (optional): ").strip()
            notes = input("Add visit notes (optional): ").strip()

            if rating:
                place["rating"] = float(rating)
            if notes:
                existing = place["notes"].strip()
                place["notes"] = f"{existing}\nVisit: {notes}".strip()

            save_places(places)
            print(f"Marked '{place['name']}' as visited.")
            return

    print("Place not found.")


def delete_place() -> None:
    places = load_places()
    if not places:
        print("No places saved yet.")
        return

    name = input("Enter the exact place name to delete: ").strip().lower()
    for index, place in enumerate(places):
        if place["name"].lower() == name:
            confirmation = input(f"Delete '{place['name']}'? (y/n): ").strip().lower()
            if confirmation == "y":
                places.pop(index)
                save_places(places)
                print("Place deleted.")
            return

    print("Place not found.")


def main() -> None:
    while True:
        print(
            "\n1. Add place\n"
            "2. List places\n"
            "3. Search places\n"
            "4. Mark as visited\n"
            "5. Delete place\n"
            "6. Exit"
        )

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_place()
        elif choice == "2":
            list_places()
        elif choice == "3":
            search_places()
        elif choice == "4":
            mark_visited()
        elif choice == "5":
            delete_place()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
