# x_post_extractor.py - Keywords

**File:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/tools/social/x_post_extractor.py`

**Total Keywords:** 122


## A

### `ad_`
- **Occurrences:** 1
- **Context:** `ad_tracking_links = soup.select("a[href*='referring_page=ad_'], a[href*='twclid=']")`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `ad_label`
- **Occurrences:** 2
- **Context:** `ad_label = soup.find(`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `ad_tracking_links`
- **Occurrences:** 2
- **Context:** `ad_tracking_links = soup.select("a[href*='referring_page=ad_'], a[href*='twclid=']")`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `analytics`
- **Occurrences:** 1
- **Context:** `views_element = soup.select_one("a[href*='/analytics']")`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `app`
- **Occurrences:** 5
- **Context:** `count_span = reply_button.select_one("span[data-testid='app-text-transition-container'] span span")`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `append`
- **Occurrences:** 2
- **Context:** `mentions.append(mention_text)`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)


## B

### `BeautifulSoup`
- **Occurrences:** 2
- **Context:** `from bs4 import BeautifulSoup`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `bcqeeo`
- **Occurrences:** 1
- **Context:** `lambda tag: tag.name and tag.text and tag.text.strip() == "Ad" and "r-bcqeeo" in tag.get("class", []...`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `beautifulsoup`
- **Occurrences:** 2
- **Context:** `from bs4 import BeautifulSoup`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `bookmark`
- **Occurrences:** 1
- **Context:** `bookmark_button = soup.find("button", {"data-testid": "bookmark"})`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `bookmark_button`
- **Occurrences:** 3
- **Context:** `bookmark_button = soup.find("button", {"data-testid": "bookmark"})`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `bs4`
- **Occurrences:** 1
- **Context:** `from bs4 import BeautifulSoup`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `button`
- **Occurrences:** 4
- **Context:** `reply_button = soup.find("button", {"data-testid": "reply"})`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)


## C

### `Container`
- **Occurrences:** 6
- **Context:** `profile_pic = soup.select_one("[data-testid='UserAvatar-Container-HenrikTaro'] img")`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `check_ad`
- **Occurrences:** 2
- **Context:** `def check_ad(soup):`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `class`
- **Occurrences:** 1
- **Context:** `lambda tag: tag.name and tag.text and tag.text.strip() == "Ad" and "r-bcqeeo" in tag.get("class", []...`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `com`
- **Occurrences:** 2
- **Context:** `data = {"platform": "x.com"}`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `container`
- **Occurrences:** 6
- **Context:** `profile_pic = soup.select_one("[data-testid='UserAvatar-Container-HenrikTaro'] img")`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `count_span`
- **Occurrences:** 12
- **Context:** `count_span = reply_button.select_one("span[data-testid='app-text-transition-container'] span span")`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)


## D

### `data`
- **Occurrences:** 36
- **Context:** `username_element = soup.select_one("div[data-testid='User-Name'] a[role='link'] span")`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `datetime`
- **Occurrences:** 2
- **Context:** `if time_element.has_attr("datetime"):`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `def`
- **Occurrences:** 2
- **Context:** `def check_ad(soup):`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `dir`
- **Occurrences:** 1
- **Context:** `handle_element = soup.select_one("div[data-testid='User-Name'] div[dir='ltr'] span")`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `display_name_element`
- **Occurrences:** 3
- **Context:** `display_name_element = user_element.find(lambda tag: tag.name and (tag.name == "span" or tag.name ==...`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `div`
- **Occurrences:** 7
- **Context:** `username_element = soup.select_one("div[data-testid='User-Name'] a[role='link'] span")`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)


## E

### `engagement_bookmark_count`
- **Occurrences:** 1
- **Context:** `data["engagement_bookmark_count"] = count_span.text.strip()`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `engagement_like_count`
- **Occurrences:** 1
- **Context:** `data["engagement_like_count"] = count_span.text.strip()`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `engagement_reply_count`
- **Occurrences:** 1
- **Context:** `data["engagement_reply_count"] = count_span.text.strip()`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `engagement_retweet_count`
- **Occurrences:** 1
- **Context:** `data["engagement_retweet_count"] = count_span.text.strip()`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `engagement_view_count`
- **Occurrences:** 1
- **Context:** `data["engagement_view_count"] = views_span.text.strip()`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)


## F

### `find`
- **Occurrences:** 11
- **Context:** `ad_label = soup.find(`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `find_all`
- **Occurrences:** 1
- **Context:** `media_elements = soup.find_all("div", {"data-testid": "tweetPhoto"})`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)


## G

### `get`
- **Occurrences:** 2
- **Context:** `lambda tag: tag.name and tag.text and tag.text.strip() == "Ad" and "r-bcqeeo" in tag.get("class", []...`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `get_text`
- **Occurrences:** 1
- **Context:** `data["post_text"] = text_element.get_text(strip=True)`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `group`
- **Occurrences:** 1
- **Context:** `data["post_id"] = post_id_match.group(1)`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)


## H

### `Henrik`
- **Occurrences:** 1
- **Context:** `display_name_element = user_element.find(lambda tag: tag.name and (tag.name == "span" or tag.name ==...`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `HenrikTaro`
- **Occurrences:** 1
- **Context:** `profile_pic = soup.select_one("[data-testid='UserAvatar-Container-HenrikTaro'] img")`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `handle_element`
- **Occurrences:** 3
- **Context:** `handle_element = soup.select_one("div[data-testid='User-Name'] div[dir='ltr'] span")`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `has_attr`
- **Occurrences:** 4
- **Context:** `if profile_pic and profile_pic.has_attr("src"):`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `hasattr`
- **Occurrences:** 1
- **Context:** `lambda tag: tag.name and tag.text and tag.text.strip() == "Ad" and "r-bcqeeo" in tag.get("class", []...`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `henrik`
- **Occurrences:** 1
- **Context:** `display_name_element = user_element.find(lambda tag: tag.name and (tag.name == "span" or tag.name ==...`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `henriktaro`
- **Occurrences:** 1
- **Context:** `profile_pic = soup.select_one("[data-testid='UserAvatar-Container-HenrikTaro'] img")`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `href`
- **Occurrences:** 7
- **Context:** `ad_tracking_links = soup.select("a[href*='referring_page=ad_'], a[href*='twclid=']")`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `html`
- **Occurrences:** 1
- **Context:** `soup = BeautifulSoup(html_content, "html.parser")`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `html_content`
- **Occurrences:** 2
- **Context:** `def x_post_extractor(html_content):`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `https`
- **Occurrences:** 1
- **Context:** `data["post_url"] = f"https://twitter.com{status_url}"`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)


## I

### `image`
- **Occurrences:** 1
- **Context:** `data["media"].append({"type": "image", "url": img["src"]})`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `img`
- **Occurrences:** 6
- **Context:** `profile_pic = soup.select_one("[data-testid='UserAvatar-Container-HenrikTaro'] img")`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `is_ad`
- **Occurrences:** 7
- **Context:** `is_ad = False`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)


## J

### `join`
- **Occurrences:** 1
- **Context:** `data["post_mentions"] = ",".join(mentions)`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `json`
- **Occurrences:** 1
- **Context:** `import json`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)


## L

### `lambda`
- **Occurrences:** 3
- **Context:** `lambda tag: tag.name and tag.text and tag.text.strip() == "Ad" and "r-bcqeeo" in tag.get("class", []...`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `len`
- **Occurrences:** 1
- **Context:** `data["media_count"] = len(data["media"])`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `like`
- **Occurrences:** 1
- **Context:** `like_button = soup.find("button", {"data-testid": "like"})`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `like_button`
- **Occurrences:** 3
- **Context:** `like_button = soup.find("button", {"data-testid": "like"})`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `link`
- **Occurrences:** 2
- **Context:** `username_element = soup.select_one("div[data-testid='User-Name'] a[role='link'] span")`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `ltr`
- **Occurrences:** 1
- **Context:** `handle_element = soup.select_one("div[data-testid='User-Name'] div[dir='ltr'] span")`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)


## M

### `media`
- **Occurrences:** 5
- **Context:** `data["media"] = []`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `media_count`
- **Occurrences:** 1
- **Context:** `data["media_count"] = len(data["media"])`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `media_elements`
- **Occurrences:** 2
- **Context:** `media_elements = soup.find_all("div", {"data-testid": "tweetPhoto"})`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `mention`
- **Occurrences:** 2
- **Context:** `for mention in mention_elements:`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `mention_elements`
- **Occurrences:** 2
- **Context:** `mention_elements = text_element.select("a[href^='/'][role='link']")`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `mention_text`
- **Occurrences:** 3
- **Context:** `mention_text = mention.text.strip()`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `mentions`
- **Occurrences:** 4
- **Context:** `mentions = []`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)


## N

### `Name`
- **Occurrences:** 8
- **Context:** `lambda tag: tag.name and tag.text and tag.text.strip() == "Ad" and "r-bcqeeo" in tag.get("class", []...`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `name`
- **Occurrences:** 8
- **Context:** `lambda tag: tag.name and tag.text and tag.text.strip() == "Ad" and "r-bcqeeo" in tag.get("class", []...`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)


## P

### `Premium`
- **Occurrences:** 2
- **Context:** `"Premium",`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `parser`
- **Occurrences:** 1
- **Context:** `soup = BeautifulSoup(html_content, "html.parser")`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `platform`
- **Occurrences:** 1
- **Context:** `data = {"platform": "x.com"}`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `post_display_time`
- **Occurrences:** 1
- **Context:** `data["post_display_time"] = time_element.text.strip()`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `post_id`
- **Occurrences:** 1
- **Context:** `data["post_id"] = post_id_match.group(1)`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `post_id_match`
- **Occurrences:** 3
- **Context:** `post_id_match = re.search(r"/status/(\d+)", status_url)`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `post_link`
- **Occurrences:** 4
- **Context:** `post_link = soup.select_one("a[href*='/status/']")`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `post_mentions`
- **Occurrences:** 1
- **Context:** `data["post_mentions"] = ",".join(mentions)`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `post_text`
- **Occurrences:** 1
- **Context:** `data["post_text"] = text_element.get_text(strip=True)`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `post_timestamp`
- **Occurrences:** 1
- **Context:** `data["post_timestamp"] = time_element["datetime"]`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `post_url`
- **Occurrences:** 1
- **Context:** `data["post_url"] = f"https://twitter.com{status_url}"`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `premium`
- **Occurrences:** 2
- **Context:** `"Premium",`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `profile_pic`
- **Occurrences:** 4
- **Context:** `profile_pic = soup.select_one("[data-testid='UserAvatar-Container-HenrikTaro'] img")`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)


## R

### `referring_page`
- **Occurrences:** 1
- **Context:** `ad_tracking_links = soup.select("a[href*='referring_page=ad_'], a[href*='twclid=']")`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `reply`
- **Occurrences:** 1
- **Context:** `reply_button = soup.find("button", {"data-testid": "reply"})`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `reply_button`
- **Occurrences:** 3
- **Context:** `reply_button = soup.find("button", {"data-testid": "reply"})`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `retweet`
- **Occurrences:** 1
- **Context:** `retweet_button = soup.find("button", {"data-testid": "retweet"})`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `retweet_button`
- **Occurrences:** 3
- **Context:** `retweet_button = soup.find("button", {"data-testid": "retweet"})`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `role`
- **Occurrences:** 2
- **Context:** `username_element = soup.select_one("div[data-testid='User-Name'] a[role='link'] span")`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)


## S

### `search`
- **Occurrences:** 1
- **Context:** `post_id_match = re.search(r"/status/(\d+)", status_url)`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `select`
- **Occurrences:** 2
- **Context:** `ad_tracking_links = soup.select("a[href*='referring_page=ad_'], a[href*='twclid=']")`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `select_one`
- **Occurrences:** 10
- **Context:** `username_element = soup.select_one("div[data-testid='User-Name'] a[role='link'] span")`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `soup`
- **Occurrences:** 18
- **Context:** `def check_ad(soup):`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `span`
- **Occurrences:** 18
- **Context:** `username_element = soup.select_one("div[data-testid='User-Name'] a[role='link'] span")`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `src`
- **Occurrences:** 4
- **Context:** `if profile_pic and profile_pic.has_attr("src"):`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `startswith`
- **Occurrences:** 1
- **Context:** `if mention_text.startswith("@"):`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `status`
- **Occurrences:** 2
- **Context:** `post_link = soup.select_one("a[href*='/status/']")`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `status/`
- **Occurrences:** 0
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `status_url`
- **Occurrences:** 3
- **Context:** `status_url = post_link["href"]`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `strip`
- **Occurrences:** 12
- **Context:** `lambda tag: tag.name and tag.text and tag.text.strip() == "Ad" and "r-bcqeeo" in tag.get("class", []...`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)


## T

### `Twitter`
- **Occurrences:** 2
- **Context:** `"Twitter",`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `tag`
- **Occurrences:** 14
- **Context:** `lambda tag: tag.name and tag.text and tag.text.strip() == "Ad" and "r-bcqeeo" in tag.get("class", []...`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `testid`
- **Occurrences:** 15
- **Context:** `username_element = soup.select_one("div[data-testid='User-Name'] a[role='link'] span")`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `text`
- **Occurrences:** 20
- **Context:** `lambda tag: tag.name and tag.text and tag.text.strip() == "Ad" and "r-bcqeeo" in tag.get("class", []...`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `text_element`
- **Occurrences:** 4
- **Context:** `text_element = soup.find("div", {"data-testid": "tweetText"})`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `time`
- **Occurrences:** 1
- **Context:** `time_element = soup.find("time")`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `time_element`
- **Occurrences:** 5
- **Context:** `time_element = soup.find("time")`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `transition`
- **Occurrences:** 5
- **Context:** `count_span = reply_button.select_one("span[data-testid='app-text-transition-container'] span span")`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `twclid`
- **Occurrences:** 1
- **Context:** `ad_tracking_links = soup.select("a[href*='referring_page=ad_'], a[href*='twclid=']")`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `tweetphoto`
- **Occurrences:** 1
- **Context:** `media_elements = soup.find_all("div", {"data-testid": "tweetPhoto"})`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `tweettext`
- **Occurrences:** 1
- **Context:** `text_element = soup.find("div", {"data-testid": "tweetText"})`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `twitter`
- **Occurrences:** 2
- **Context:** `"Twitter",`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `type`
- **Occurrences:** 1
- **Context:** `data["media"].append({"type": "image", "url": img["src"]})`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)


## U

### `User`
- **Occurrences:** 3
- **Context:** `username_element = soup.select_one("div[data-testid='User-Name'] a[role='link'] span")`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `UserAvatar`
- **Occurrences:** 1
- **Context:** `profile_pic = soup.select_one("[data-testid='UserAvatar-Container-HenrikTaro'] img")`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `url`
- **Occurrences:** 1
- **Context:** `data["media"].append({"type": "image", "url": img["src"]})`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `user`
- **Occurrences:** 3
- **Context:** `username_element = soup.select_one("div[data-testid='User-Name'] a[role='link'] span")`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `user_display_name`
- **Occurrences:** 1
- **Context:** `data["user_display_name"] = display_name_element.text.strip()`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `user_element`
- **Occurrences:** 4
- **Context:** `user_element = soup.find("div", {"data-testid": "User-Name"})`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `user_handle`
- **Occurrences:** 1
- **Context:** `data["user_handle"] = username_element.text.strip()`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `user_profile_pic_url`
- **Occurrences:** 1
- **Context:** `data["user_profile_pic_url"] = profile_pic["src"]`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `useravatar`
- **Occurrences:** 1
- **Context:** `profile_pic = soup.select_one("[data-testid='UserAvatar-Container-HenrikTaro'] img")`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `username_element`
- **Occurrences:** 6
- **Context:** `username_element = soup.select_one("div[data-testid='User-Name'] a[role='link'] span")`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)


## V

### `views_element`
- **Occurrences:** 3
- **Context:** `views_element = soup.select_one("a[href*='/analytics']")`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

### `views_span`
- **Occurrences:** 3
- **Context:** `views_span = views_element.select_one("span[data-testid='app-text-transition-container'] span span")`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)


## X

### `x_post_extractor`
- **Occurrences:** 1
- **Context:** `def x_post_extractor(html_content):`
- **See:** [x_post_extractor.py docs](./x_post_extractor_docs.md)

