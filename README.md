# TripAdvisor Scraper API

Scrape TripAdvisor with a JSON API. This repo has working Python examples for DataGuru's TripAdvisor scraper APIs: TripAdvisor Attraction Details and TripAdvisor Attraction Search.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0012 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## TripAdvisor APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [TripAdvisor Attraction Details](#tripadvisor-attraction-details) | Get a TripAdvisor attraction from its URL, including rating, review count, ranking, awards, description, address and coordinates, contact details, opening hours, suggested duration, recent reviews, tickets and tours, and nearby places. | $0.0012 | [https://dataguru.cc/apis/tripadvisor-attraction-details/](https://dataguru.cc/apis/tripadvisor-attraction-details/) |
| [TripAdvisor Attraction Search](#tripadvisor-attraction-search) | Search TripAdvisor for a destination and get its ranked things to do with traveler ratings, review counts, categories, neighborhoods, ticket prices, descriptions and photos. | $0.0076 | [https://dataguru.cc/apis/tripadvisor-attraction-search/](https://dataguru.cc/apis/tripadvisor-attraction-search/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/tripadvisor-scraper-api.git
cd tripadvisor-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py tripadvisor-attraction-details
```

## Examples

Every example covers all 2 TripAdvisor APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O tripadvisor.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### TripAdvisor Attraction Details

Get a TripAdvisor attraction from its URL, including rating, review count, ranking, awards, description, address and coordinates, contact details, opening hours, suggested duration, recent reviews, tickets and tours, and nearby places.

- Endpoint: `POST https://api.dataguru.cc/api/v1/tripadvisor/attractions/details`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/tripadvisor-attraction-details/
- Documentation: https://dataguru.cc/documentation/tripadvisor-attraction-details/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `attraction_url` | string | yes | Full TripAdvisor attraction URL (e.g. https://www.tripadvisor.com/Attraction_Review-g294265-d2149128-Reviews-Gardens_by_the_Bay-Singapore.html). |
| `location` | string | no | Two-letter country code to fetch the page from (default US). |

**Response fields:** `location_id`, `geo_id`, `name`, `url`, `rating`, `review_count`, `ranking`, `ranking_position`, `award`, `description`, `address`, `neighborhood`, `neighborhood_description`, `latitude`, `longitude`, `phone`, `website`, `opening_hours`, `opening_hours_summary`, `open_now`, `duration`, `breadcrumbs`, `images`, `photo_count`, `reviews`, `tickets_and_tours`, `nearby`, `time_taken`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/tripadvisor/attractions/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"attraction_url": "https://www.tripadvisor.com/Attraction_Review-g294265-d2149128-Reviews-Gardens_by_the_Bay-Singapore.html"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "location_id": "2149128",
  "geo_id": "294265",
  "name": "Gardens by the Bay",
  "url": "https://www.tripadvisor.com/Attraction_Review-g294265-d2149128-Reviews-Gardens_by_the_Bay-Singapore.html",
  "rating": 4.7,
  "review_count": 62650,
  "ranking": "#2 of 1,340 things to do in Singapore",
  "ranking_position": 2,
  "award": "Travelers’ Choice Best of the Best 2026",
  "description": "An integral part of Singapore's \"City in a Garden\" vision, Gardens by the Bay spans a total of 101 hectares of prime land at the heart of Singapore's new downtown - Marina Bay. Comprising three waterfront gardens - Bay South, Bay East and Bay Central - Gardens by the Bay will be a showcase of horticulture and garden artistry that will bring the world of plants to Singapore and present Singapore…",
  "address": {
    "full": "18 Marina Gardens Drive Supertree Grove, Singapore 018953 Singapore",
    "street": "18 Marina Gardens Drive Supertree Grove",
    "postal_code": "018953",
    "country": "SG"
  },
  "neighborhood": "Central Area/City Area",
  "neighborhood_description": "Singapore's Central Area, also known as the City Area, is a treasure trove of cultural, historical, and modern attractions. Uncover the rich history of this neighborhood at the National Museum of Singapore or the Asian Civilisations Museum. Marvel at iconic landmarks such as the Marina Bay Sands and the towering skyscrapers that punctuate the skyline. The Central Area is a food lover's paradise…",
  "latitude": 1.281566,
  "longitude": 103.86361,
  "phone": "+1 555-0100",
  "website": "http://www.gardensbythebay.com.sg",
  "opening_hours": [
    {
      "day": "Monday",
      "hours": [
        "5:00 AM - 2:00 AM"
      ]
    },
    {
      "day": "Tuesday",
      "hours": [
        "5:00 AM - 2:00 AM"
      ]
    },
    {
      "day": "Wednesday",
      "hours": [
        "5:00 AM - 2:00 AM"
      ]
    }
  ],
  "opening_hours_summary": "Mo-Su 05:00-02:00",
  "open_now": null,
  "duration": "More than 3 hours",
  "breadcrumbs": [
    {
      "name": "Asia",
      "url": "https://www.tripadvisor.com/Tourism-g2-Asia-Vacations.html"
    },
    {
      "name": "Singapore",
      "url": "https://www.tripadvisor.com/Tourism-g294262-Singapore-Vacations.html"
    },
    {
      "name": "Singapore",
      "url": "https://www.tripadvisor.com/Tourism-g294265-Singapore-Vacations.html"
    }
  ],
  "images": [
    "https://dynamic-media-cdn.tripadvisor.com/media/photo-o/05/d9/0e/f0/gardens-by-the-bay.jpg?w=1200&h=-1&s=1"
  ],
  "photo_count": 67286,
  "reviews": [
    {
      "review_id": "1088840467",
      "title": "What a beautiful place",
      "text": "This is one of the most remarkable places I have been to in years. Take a tour around the cloud forest and experience dinosaurs from the Lost World… breathtaking.\nThen go around the flower garden with Disney displays.\nThe sky walk is sensational, although a little scary for anyone not too good with heights.\nFinally go around the flower dome, currently with lots of Christmas bits in and around the…",
      "rating": 5.0,
      "author": "CoolDad66",
      "author_location": "Bury St. Edmunds, United Kingdom",
      "author_contributions": 81,
      "visit_date": "Dec 2026",
      "trip_type": "Couples",
      "written_date": "December 14, 2026",
      "helpful_votes": 0,
      "url": "https://www.tripadvisor.com/ShowUserReviews-g294265-d2149128-r1088840467-Gardens_by_the_Bay-Singapore.html"
    },
    {
      "review_id": "1088787999",
      "title": "Enthralling domes and peaceful gardens.",
      "text": "We’ve been here twice before and it never ceases to amaze. The closer you look the more you discover. There is a huge range of plants in the 2 domes and the remarkable thing is that they all seem to be in immaculate condition. Not a weed in sight either! The various sculptures and themed additions are brilliantly done and seem to blend into the plants so seamlessly. The outside gardens are also a…",
      "rating": 5.0,
      "author": "RoverP",
      "author_location": "Inverness, United Kingdom",
      "author_contributions": 891,
      "visit_date": "Dec 2026",
      "trip_type": "Couples",
      "written_date": "December 14, 2026",
      "helpful_votes": 0,
      "url": "https://www.tripadvisor.com/ShowUserReviews-g294265-d2149128-r1088787999-Gardens_by_the_Bay-Singapore.html"
    },
    {
      "review_id": "1088761743",
      "title": "It's ok",
      "text": "It was an experience bellow the expectations. To crowded. The domes are super expensive and not that inetesting.",
      "rating": 3.0,
      "author": "ppa10",
      "author_location": "Lisbon, Portugal",
      "author_contributions": 3532,
      "visit_date": "Dec 2026",
      "trip_type": "Solo",
      "written_date": "December 14, 2026",
      "helpful_votes": 0,
      "url": "https://www.tripadvisor.com/ShowUserReviews-g294265-d2149128-r1088761743-Gardens_by_the_Bay-Singapore.html"
    }
  ],
  "tickets_and_tours": [
    {
      "title": "Singapore Guided Tour with 2 Light Shows & 40 minute River Cruise",
      "url": "https://www.tripadvisor.com/AttractionProductReview-g294265-d33010182-Singapore_Guided_Tour_with_2_Light_Shows_40_minute_River_Cruise-Singapore.html",
      "price_from": 34.0,
      "original_price": 36.0,
      "currency": "USD",
      "duration": "4h",
      "info": "Private and Luxury",
      "review_count": 19,
      "free_cancellation": true,
      "labels": [
        "5",
        "% off"
      ],
      "image": "https://dynamic-media-cdn.tripadvisor.com/media/photo-o/35/2f/af/73/caption.jpg?w=800&h=800&s=1"
    },
    {
      "title": "Private Tour Singapore Nighttime sightseeing + River Cruise",
      "url": "https://www.tripadvisor.com/AttractionProductReview-g294265-d27785364-Private_Tour_Singapore_Nighttime_sightseeing_River_Cruise-Singapore.html",
      "price_from": 163.0,
      "original_price": 181.0,
      "currency": "USD",
      "duration": "3h 30m",
      "info": "Private and Luxury",
      "review_count": 56,
      "free_cancellation": true,
      "labels": [
        "10",
        "% off"
      ],
      "image": "https://dynamic-media-cdn.tripadvisor.com/media/photo-o/2f/fe/b4/23/caption.jpg?w=800&h=800&s=1"
    },
    {
      "title": "Light to night guided tour: Water B River Cruise & 02 Light Shows",
      "url": "https://www.tripadvisor.com/AttractionProductReview-g294265-d32999558-Light_to_night_guided_tour_Water_B_River_Cruise_02_Light_Shows-Singapore.html",
      "price_from": 32.0,
      "original_price": 36.0,
      "currency": "USD",
      "duration": "4h",
      "info": "Private and Luxury",
      "review_count": 27,
      "free_cancellation": true,
      "labels": [
        "10",
        "% off"
      ],
      "image": "https://dynamic-media-cdn.tripadvisor.com/media/photo-o/35/2f/4e/2c/caption.jpg?w=800&h=800&s=1"
    }
  ],
  "nearby": [
    {
      "type": "restaurant",
      "name": "Hopscotch (gardens By The Bay)",
      "url": "https://www.tripadvisor.com/Restaurant_Review-g294265-d25152754-Reviews-Hopscotch_gardens_By_The_Bay-Singapore.html",
      "rating": 4.7,
      "review_count": 184,
      "distance": "322 ft",
      "categories": [
        "$$ - $$$",
        "Bar",
        "Fusion",
        "Vegan options"
      ],
      "image": "https://dynamic-media-cdn.tripadvisor.com/media/photo-o/2f/45/8b/98/hopscotch-gardens-by.jpg?w=200&h=-1&s=1"
    },
    {
      "type": "restaurant",
      "name": "Spago Dining Room by Wolfgang Puck",
      "url": "https://www.tripadvisor.com/Restaurant_Review-g294265-d8683187-Reviews-Spago_Dining_Room_by_Wolfgang_Puck-Singapore.html",
      "rating": 4.7,
      "review_count": 2625,
      "distance": "0.2 mi",
      "categories": [
        "$$$$",
        "American",
        "Bar",
        "Vegetarian friendly"
      ],
      "image": "https://dynamic-media-cdn.tripadvisor.com/media/photo-o/2e/07/7e/29/big-eye-tuna-tartare.jpg?w=100&h=-1&s=1"
    },
    {
      "type": "restaurant",
      "name": "Spago Bar & Lounge",
      "url": "https://www.tripadvisor.com/Restaurant_Review-g294265-d13110781-Reviews-Spago_Bar_Lounge-Singapore.html",
      "rating": 4.8,
      "review_count": 2962,
      "distance": "0.2 mi",
      "categories": [
        "$$ - $$$",
        "Bar",
        "International",
        "Vegetarian friendly"
      ],
      "image": "https://dynamic-media-cdn.tripadvisor.com/media/photo-o/34/e2/f2/da/every-hour-is-social.jpg?w=200&h=-1&s=1"
    }
  ],
  "time_taken": 2.73,
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "TripAdvisor Attraction Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### TripAdvisor Attraction Search

Search TripAdvisor for a destination and get its ranked things to do with traveler ratings, review counts, categories, neighborhoods, ticket prices, descriptions and photos.

- Endpoint: `POST https://api.dataguru.cc/api/v1/tripadvisor/attractions/search`
- Price: $0.0076 per successful request ($7.60 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/tripadvisor-attraction-search/
- Documentation: https://dataguru.cc/documentation/tripadvisor-attraction-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of attractions to return (1-90). Default: `30`. |
| `location` | string | no | Two-letter country code to search from (default US). |
| `query` | string | yes | Destination to search, e.g. "Singapore" or "Paris, France", or a TripAdvisor Things to Do URL. |

**Response fields:** `query`, `destination`, `total_results`, `count`, `results`, `time_taken`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/tripadvisor/attractions/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "Singapore"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "query": "Singapore",
  "destination": {
    "geo_id": "294265",
    "name": "Singapore Singapore, Asia",
    "title": "Top 15 Things to Do in Singapore, Singapore - Singapore Attractions",
    "latitude": null,
    "longitude": null,
    "url": "https://www.tripadvisor.com/Attractions-g294265-Activities-Singapore.html"
  },
  "total_results": 4369,
  "count": 30,
  "results": [
    {
      "rank": 1,
      "location_id": "2149128",
      "geo_id": "294265",
      "name": "Gardens by the Bay",
      "url": "https://www.tripadvisor.com/Attraction_Review-g294265-d2149128-Reviews-Gardens_by_the_Bay-Singapore.html",
      "rating": 4.7,
      "review_count": 62650,
      "categories": [
        "Points of Interest & Landmarks",
        "Gardens"
      ],
      "neighborhood": "Marina Bay",
      "open_status": "Open now",
      "price_from": 10.0,
      "price_currency": "USD",
      "price_text": "Admission tickets from $10",
      "description": "An integral part of Singapore's \"City in a Garden\" vision, Gardens by the Bay spans a total of 101 hectares of prime land at the heart of Singapore's new downtown - Marina Bay. Comprising three waterfront",
      "review_snippet": "",
      "image": "https://dynamic-media-cdn.tripadvisor.com/media/photo-o/05/d9/0e/f0/gardens-by-the-bay.jpg?w=500&h=-1&s=1",
      "award": "Travelers' Choice 2026 Winner",
      "latitude": null,
      "longitude": null
    },
    {
      "rank": 2,
      "location_id": "310900",
      "geo_id": "294265",
      "name": "Singapore Botanic Gardens",
      "url": "https://www.tripadvisor.com/Attraction_Review-g294265-d310900-Reviews-Singapore_Botanic_Gardens-Singapore.html",
      "rating": 4.7,
      "review_count": 20268,
      "categories": [
        "Parks",
        "Gardens"
      ],
      "neighborhood": "Tanglin",
      "open_status": "Open now",
      "price_from": 12.0,
      "price_currency": "USD",
      "price_text": "Admission tickets from $12",
      "description": "",
      "review_snippet": "IMO, the fantastic National Orchid Garden inside the larger Botanic Gardens is well-worth the admission fee.",
      "image": "https://dynamic-media-cdn.tripadvisor.com/media/photo-o/11/7f/e5/ce/beautiful-botanic-gardens.jpg?w=500&h=400&s=1",
      "award": "Travelers' Choice 2026 Winner",
      "latitude": null,
      "longitude": null
    },
    {
      "rank": 9,
      "location_id": "678639",
      "geo_id": "294265",
      "name": "Singapore Flyer",
      "url": "https://www.tripadvisor.com/Attraction_Review-g294265-d678639-Reviews-Singapore_Flyer-Singapore.html",
      "rating": 4.4,
      "review_count": 17540,
      "categories": [
        "Points of Interest & Landmarks",
        "Observation Decks & Towers"
      ],
      "neighborhood": "Marina Bay",
      "open_status": "Open now",
      "price_from": 36.0,
      "price_currency": "USD",
      "price_text": "Admission tickets from $36",
      "description": "At 165 metres tall, Singapore Flyer is a masterpiece of urban architecture and engineering that showcases not only the mesmerizing cosmopolitan cityscape of the tropical Lion City, but even the surrounding",
      "review_snippet": "",
      "image": "https://dynamic-media-cdn.tripadvisor.com/media/photo-o/2f/ad/1f/18/singapore-flyer.jpg?w=500&h=400&s=1",
      "award": "Travelers' Choice 2026 Winner",
      "latitude": null,
      "longitude": null
    }
  ],
  "time_taken": 67.49,
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "TripAdvisor Attraction Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
