import os
from dotenv import load_dotenv
from pymongo import MongoClient
import certifi

load_dotenv()

MONGODB_URI = os.getenv("API_KEY")
client = MongoClient(
    MONGODB_URI,
    tls=True,
    tlsCAFile=certifi.where()
)

db = client["news_db"]
collection = db["articles"]


articles = [

    {
        "title": "NASA Artemis I Mission Success",
        "source": "NASA",
        "date": "2022-12-11",
        "summary": "NASA successfully completed the Artemis I mission around the Moon.",
        "url": "https://www.nasa.gov/artemis-1",
        "image_url": "https://www.nasa.gov/wp-content/uploads/2023/03/gpn-2001-000014.jpg",
        "tags": ["science", "space"]
    },
    {
        "title": "US economy slowed sharply in the fourth quarter, expanding at a rate of just 1.4%.",
        "source": "CNN",
        "date": "2023-07-10",
        "summary": "The US economy grew at a much slower pace in the final months of 2025 as the historic government shutdown weighed on economic activity, ending a year that saw the weakest growth since the pandemic",
        "url": "https://www.cnn.com/2026/02/20/economy/us-gdp-economy-q4",
        "image_url": "https://media.cnn.com/api/v1/images/stellar/prod/gettyimages-2248285080.jpg?c=original&q=w_860,c_fill/f_avif",
        "tags": ["economy", "finance"]
    },
    {
        "title": "Education Department layoffs hit offices that oversee special education and civil rights enforcement",
        "source": "AP News",
        "date": "2023-06-30",
        "summary": "A new round of layoffs at the Education Department is depleting an agency that was hit hard in the Trump administration’s previous mass firings, threatening new disruption to the nation’s students and schools in areas from special education to civil rights enforcement to after-school programs",
        "url": "https://apnews.com/article/layoffs-education-department-special-education-shutdown-3c066e2b1799c96a50e14dd63f46cd96",
        "image_url": "https://dims.apnews.com/dims4/default/65919a3/2147483647/strip/true/crop/6000x3998+0+1/resize/980x653!/format/webp/quality/90/?url=https%3A%2F%2Fassets.apnews.com%2F5c%2F72%2Ffa76b70b14fd460a0f4a68655a68%2F3e5d8924e4f0429bb73024ef3920aca6",
        "tags": ["politics", "education"]
    },
    {
        "title": "Apple Vision Pro upgraded with the powerful M5 chip and comfortable Dual Knit Band",
        "source": "The Verge",
        "date": "2023-06-05",
        "summary": "The latest version improves performance, display rendering, battery life, and comfort, while offering innovative features with visionOS 26 and all-new spatial apps and Apple Immersive content.",
        "url": "https://www.apple.com/newsroom/2025/10/apple-vision-pro-upgraded-with-the-m5-chip-and-dual-knit-band/",
        "image_url": "https://www.apple.com/newsroom/images/2025/10/apple-vision-pro-upgraded-with-the-m5-chip-and-dual-knit-band/article/Apple-Vision-Pro-M5-and-R1-chips-251015_big.jpg.large.jpg",
        "tags": ["technology", "business"]
    },
    {
        "title": "NASA preparing for Artemis 2 rollback to fix upper stage problem",
        "source": "NASA",
        "date": "2026-02-21",
        "summary": "n a brief statement, NASA said it was preparing to roll the SLS back from Launch Complex 39B at the Kennedy Space Center to the Vehicle Assembly Building after engineers found that helium flow in the rocket’s upper stage had been interrupted.",
        "url": "https://spacenews.com/nasa-preparing-for-artemis-2-rollback-to-fix-upper-stage-problem/",
        "image_url": "https://i0.wp.com/spacenews.com/wp-content/uploads/2026/02/art2-20260202.jpeg?resize=1200%2C800&ssl=1",
        "tags": ["science", "space"]
    },
    {
        "title": "Tensions between the Pentagon and AI giant Anthropic reach a boiling point",
        "source": "NBC News",
        "date": "2026-02-20",
        "summary": "Anthropic, the creator of the Claude chatbot system and a frontier AI company with a defense contract worth up to $200 million, has built its brand around the promotion of AI safety, touting red lines the company says it won’t cross. Now, the Pentagon appears to be pushing those boundaries",
        "url": "https://www.nbcnews.com/tech/security/anthropic-ai-defense-war-venezuela-maduro-rcna259603",
        "image_url": "https://media-cldnry.s-nbcnews.com/image/upload/t_fit-1000w,f_auto,q_auto:best/rockcms/2026-02/260218-pete-hegseth-gk-b447ec.jpg",
        "tags": ["technology", "politics", "AI"]
    },
    {
        "title": "ChatGPT’s Translation Skills Parallel Most Human Translators ",
        "source": "IEEE Spectrum",
        "date": "2026-02-12",
        "summary": "A few years ago, humans were clearly superior to machine learning algorithms in tasks such as language translation. But now, these once distinct lines dividing capabilities are becoming blurred.",
        "url": "https://spectrum.ieee.org/chatgpt-translate-skills-human-comparison",
        "image_url": "https://spectrum.ieee.org/media-library/illustration-of-latin-and-chinese-characters-being-translated-on-a-smartphone.jpg?id=63854253&width=1200&height=900",
        "tags": ["technology", "AI"]
    },
    {
        "title": "JPMorgan Admits It Shut Trump’s Accounts After Jan. 6 Capitol Attack",
        "source": "The New York Times",
        "date": "2026-02-21",
        "summary":  "For years, President Trump has complained that his personal and business bank accounts were deliberately closed after the Jan 6., 2021, attack on the Capitol.",
        "url": "https://www.nytimes.com/2026/02/21/business/jpmorgan-trump-debanking.html",
        "image_url": "https://static01.nyt.com/images/2026/02/21/multimedia/21biz-jpmorgan-trump-01-phtl/21biz-jpmorgan-trump-01-phtl-jumbo.jpg?quality=75&auto=webp",
        "tags": ["finance", "politics", "business"]
    },
    {
        "title": "",
        "source": "",
        "date": "",
        "summary": "",
        "url": "",
        "image_url": "",
        "tags": []
    }
]

collection.insert_many(articles)
print("Database seeded!")