import requests
import os
from tavily import TavilyClient
from dotenv import load_dotenv
load_dotenv()

# =========================
# Calculator Tool
# =========================
import math


def calculator(
    operation: str,
    a: float,
    b: float = 0
) -> str:
    """
    Advanced calculator tool.

    Supported operations:
    add, subtract, multiply, divide,
    modulus, power, square, cube,
    sqrt, cbrt, factorial,
    percentage, abs

    Examples:
    operation="add", a=10, b=20
    operation="power", a=2, b=5
    operation="square", a=10
    operation="sqrt", a=81
    """

    operation = operation.lower()

    try:

        if operation == "add":
            return f"Result: {a + b}"

        elif operation == "subtract":
            return f"Result: {a - b}"

        elif operation == "multiply":
            return f"Result: {a * b}"

        elif operation == "divide":
            if b == 0:
                return "Division by zero is not allowed."
            return f"Result: {a / b}"

        elif operation == "modulus":
            return f"Result: {a % b}"

        elif operation == "power":
            return f"Result: {a ** b}"

        elif operation == "square":
            return f"Result: {a ** 2}"

        elif operation == "cube":
            return f"Result: {a ** 3}"

        elif operation == "sqrt":
            if a < 0:
                return "Cannot calculate square root of a negative number."
            return f"Result: {math.sqrt(a)}"

        elif operation == "cbrt":
            return f"Result: {a ** (1/3)}"

        elif operation == "factorial":
            if a < 0:
                return "Factorial is not defined for negative numbers."

            if not float(a).is_integer():
                return "Factorial only works with integers."

            return f"Result: {math.factorial(int(a))}"

        elif operation == "percentage":
            return f"Result: {(a / b) * 100}%"

        elif operation == "abs":
            return f"Result: {abs(a)}"

        else:
            return (
                "Invalid operation.\n"
                "Supported operations:\n"
                "add, subtract, multiply, divide,\n"
                "modulus, power, square, cube,\n"
                "sqrt, cbrt, factorial,\n"
                "percentage, abs"
            )

    except Exception as e:
        return f"Calculator Error: {str(e)}"

# =========================
# Currency Converter Tool
# =========================
def currency_converter(
    amount: float,
    from_currency: str,
    to_currency: str
) -> str:
    """
    Convert one currency to another using live exchange rates.
    """

    try:
        from_currency = from_currency.upper()
        to_currency = to_currency.upper()

        url = f"https://open.er-api.com/v6/latest/{from_currency}"

        response = requests.get(url, timeout=5)

        if response.status_code != 200:
            return "Unable to fetch exchange rates."

        data = response.json()

        if to_currency not in data["rates"]:
            return "Invalid currency code."

        rate = data["rates"][to_currency]

        converted = amount * rate

        return (
            f"{amount} {from_currency} = "
            f"{converted:.2f} {to_currency}\n"
            f"Live Rate: 1 {from_currency} = {rate:.4f} {to_currency}"
        )

    except Exception as e:
        return f"Currency conversion error: {str(e)}"


# =========================
# Weather Tool
# =========================
def get_weather(city: str) -> str:
    """
    Get current weather information for a city.
    """

    try:
        city = city.strip()

        url = f"https://wttr.in/{city}?format=3"

        response = requests.get(url, timeout=5)

        if response.status_code != 200:
            return f"Unable to fetch weather for {city}"

        return response.text

    except Exception as e:
        return f"Weather error: {str(e)}"


# =========================
# Interview Questions Tool
# =========================
import os
from tavily import TavilyClient


def interview_questions(topic: str) -> str:
    """
    Fetch latest interview questions from the web using Tavily.
    """

    try:
        api_key = os.getenv("TAVILY_API_KEY")

        if not api_key:
            return "TAVILY_API_KEY not found."

        tavily = TavilyClient(api_key=api_key)

        query = f"Top {topic} interview questions for AI Engineer with answers"

        response = tavily.search(
            query=query,
            search_depth="advanced",
            max_results=5
        )

        results = response.get("results", [])

        if not results:
            return f"No interview questions found for {topic}."

        answer = f"Latest {topic.upper()} Interview Questions:\n\n"

        for i, result in enumerate(results, start=1):
            answer += (
                f"Source {i}\n"
                f"Title: {result.get('title', 'N/A')}\n"
                f"Content: {result.get('content', 'N/A')}\n"
                f"URL: {result.get('url', 'N/A')}\n\n"
            )

        return answer

    except Exception as e:
        return f"Interview Tool Error: {str(e)}"


# =========================
# Research Tool
# =========================
import os
from tavily import TavilyClient
from dotenv import load_dotenv

load_dotenv()


def research_topic(topic: str) -> str:
    """
    Research a topic using Tavily web search.
    """

    try:
        api_key = os.getenv("TAVILY_API_KEY")

        if not api_key:
            return "TAVILY_API_KEY not found in .env file."

        client = TavilyClient(api_key=api_key)

        response = client.search(
            query=topic,
            search_depth="advanced",
            max_results=5
        )

        results = response.get("results", [])

        if not results:
            return f"No information found for '{topic}'."

        answer = f"Research Results for: {topic}\n\n"

        for index, result in enumerate(results, start=1):
            title = result.get("title", "No Title")
            content = result.get("content", "No content available.")
            url = result.get("url", "")

            answer += (
                f"{index}. {title}\n"
                f"{content}\n"
                f"Source: {url}\n\n"
            )

        return answer

    except Exception as e:
        return f"Research error: {str(e)}"


def test_tavily_key() -> str:
    import os

    key = os.getenv("TAVILY_API_KEY")

    if key:
        return f"Key found: {key[:10]}..."
    else:
        return "TAVILY_API_KEY NOT FOUND"