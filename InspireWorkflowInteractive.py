import asyncio
from typing import Any, Dict, List
from workflow_engine import Workflow, step
from utils.poster_api import create_async  # פונקציה קיימת שלך ליצירת פוסטר

# ------------------------
# אירועים
# ------------------------
class ContextEvent:
    """מכיל פסקה בסיסית להשראה"""
    def __init__(self, context: str):
        self.context = context

class QuoteEvent:
    """מכיל משפט השראה קצר"""
    def __init__(self, quote: str):
        self.quote = quote

class PostersCollectionEvent:
    """מכיל מספר פוסטרים"""
    def __init__(self, posters: List[Dict[str, Any]]):
        self.posters = posters

class SelectionPosterEvent:
    """מכיל את הפוסטר שנבחר"""
    def __init__(self, selected_poster: Dict[str, Any]):
        self.selected_poster = selected_poster

class StopEvent:
    """אירוע סיום – הפוסטר הסופי"""
    def __init__(self, result: Dict[str, Any]):
        self.result = result

# ------------------------
# Workflow אינטראקטיבי
# ------------------------
class InspireWorkflowInteractive(Workflow):

    @step
    async def generate_context(self, ev: dict) -> ContextEvent:
        """
        שלב 1 – יצירת פסקה בסיסית מהקלט של המשתמש
        ev: {"topic": str, "tone": str, "language": str}
        """
        response = llm.complete(
            f"כתוב פסקה מעמיקה ומקיפה בנושא: {ev.get('topic', 'חדשנות')}, "
            f"בטון: {ev.get('tone', 'מעורר השראה')}, בשפה: {ev.get('language', 'עברית')}."
        )
        print("Generated Context:", response.text)
        return ContextEvent(context=response.text)

    @step
    async def generate_quote(self, ev: ContextEvent) -> QuoteEvent:
        """
        שלב 2 – הפקת משפט השראה קצר מהפסקה
        """
        response = llm.complete(
            f"נסח משפט השראה קצר, חד וקולע מהפסקה הזו: {ev.context}"
        )
        print("Generated Quote:", response.text)
        return QuoteEvent(quote=response.text)

    @step
    async def generate_multiple_posters(self, ev: QuoteEvent, count: int = 3) -> PostersCollectionEvent:
        """
        שלב 3 – יצירת מספר פוסטרים מהציטוט הקצר
        משתמש ב-create_async שלך
        """
        posters = []
        for i in range(count):
            poster = await create_async(
                style="איור בצבעי פחם",
                quote=ev.quote,
                typography_style="",
                custom_art_style="ללא דמויות כלל בשום אופן",
                aspect_ratio="1:1",
                size="1024x1024"
            )
            print(f"Generated Poster {i+1}:", poster)
            posters.append(poster)
        return PostersCollectionEvent(posters=posters)

    @step
    async def rank_posters(self, ev: PostersCollectionEvent) -> PostersCollectionEvent:
        """
        שלב 4 – דירוג הפוסטרים
        כרגע לפי סדר יצירה (אפשר לשדרג לקריטריונים מקצועיים)
        """
        ranked = ev.posters
        print("Ranked Posters:", ranked)
        return PostersCollectionEvent(posters=ranked)

    @step
    async def present_posters_to_user(self, ev: PostersCollectionEvent) -> SelectionPosterEvent:
        """
        שלב 5 – הצגת הפוסטרים למשתמש ובחירה אינטראקטיבית
        הדגמה: מדפיס את כל הפוסטרים ובוחר לפי קלט מהקונסול
        """
        print("\nAvailable Posters:")
        for idx, poster in enumerate(ev.posters):
            print(f"[{idx}] URL: {poster.get('image_url', 'No URL')}")

        while True:
            try:
                choice = int(input("בחר את מספר הפוסטר הרצוי: "))
                if 0 <= choice < len(ev.posters):
                    break
                else:
                    print("מספר לא חוקי. נסה שוב.")
            except ValueError:
                print("הכנס מספר חוקי.")

        selected = ev.posters[choice]
        print("Selected Poster:", selected)
        return SelectionPosterEvent(selected_poster=selected)

    @step
    async def save_final_poster(self, ev: SelectionPosterEvent) -> StopEvent:
        """
        שלב 6 – החזרת הפוסטר הסופי
        """
        result = ev.selected_poster
        print("Final Poster Result:", result)
        return StopEvent(result=result)

# ------------------------
# דוגמה להרצה
# ------------------------
async def main():
    workflow = InspireWorkflowInteractive()

    # קלט מהמשתמש – דינמי
    start_event = {
        "topic": input("הכנס נושא לפוסטר: "),
        "tone": input("הכנס טון (למשל מעורר השראה): "),
        "language": input("בחר שפה: ")
    }

    final_result = await workflow.run(start_event, timeout=300)
    print("\nFinal Result:", final_result)

if __name__ == "__main__":
    asyncio.run(main())
