"""
Web Crawler (The Exact Question)
Objective: Implement a web crawler, starting from startUrl, to find all URLs with the same hostname using HtmlParser.getUrls(url).Rules: Do not crawl the same link twice; stay within the same hostname.Notes: "http://news.yahoo.com" and "http://news.yahoo.com/" are considered different.Constraints: Max 1000 URLs, max 300 characters per URL.

2. LeetCode 1242: Web Crawler Multithreaded (The Exact Concurrency Follow-up)
Objective: Implement a multi-threaded web crawler with the same functional requirements as 1236.Notes: getUrls(String url) is a blocking function, and a single-threaded solution will exceed the time limit.

3. The System Design Follow-up (The Exact Problem Prompt)This follow-up applies to a distributed system scenario:Scenario: 10,000 nodes and 1 billion URLs.Challenges: How to minimize communication, distribute work equally, handle node failure, and determine when crawling is complete.
"""