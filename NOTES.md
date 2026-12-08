# Notes

- Fixed city alias matching to ignore case.
- Fixed experience parsing to identify the minimum number in a range.
- Fixed duplicate detection to ignore case in company, title, and city.
- Added search filtering by city and role, with fresher-only filtering by default.
- Added a GET /jobs API endpoint that returns JSON.
- Sorted search results by posted date, newest first.
- Used Python's built-in HTTP server without additional runtime dependencies.
- Kept the supplied tests unchanged.
- Did not implement pagination, authentication, or deployment.
