# fb_post_extractor.py - Keywords

**File:** `advanced_ai_agents/multi_agent_apps/ai_news_and_podcast_agents/beifong/tools/social/fb_post_extractor.py`

**Total Keywords:** 241


## A

### `Any`
- **Occurrences:** 15
- **Context:** `from typing import Dict, Any`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `accessibility_caption`
- **Occurrences:** 4
- **Context:** `"accessibility_caption": media.get("accessibility_caption", ""),`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `actor_photo`
- **Occurrences:** 4
- **Context:** `actor_photo = (context_sections.get("story") or {}).get("comet_sections", {}).get("actor_photo", {})`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `actors`
- **Occurrences:** 5
- **Context:** `actors = story_node.get("actors", [])`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `actors_info`
- **Occurrences:** 6
- **Context:** `actors_info = extract_actors_info(story_node)`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `analysis_reasoning`
- **Occurrences:** 1
- **Context:** `"analysis_reasoning": None,`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `any`
- **Occurrences:** 15
- **Context:** `from typing import Dict, Any`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `append`
- **Occurrences:** 13
- **Context:** `posts.append(parse_facebook_post(post["node"]))`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `attachment`
- **Occurrences:** 14
- **Context:** `for attachment in attachments:`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `attachment_data`
- **Occurrences:** 2
- **Context:** `attachment_data = {`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `attachment_type`
- **Occurrences:** 5
- **Context:** `attachment_type = attachment.get("type", "")`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `attachments`
- **Occurrences:** 11
- **Context:** `attachments_info = {"attachments": [], "photos": [], "videos": [], "links": []}`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `attachments_info`
- **Occurrences:** 6
- **Context:** `attachments_info = extract_attachments(story_node)`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `audience`
- **Occurrences:** 1
- **Context:** `privacy_info = {"privacy_scope": "", "audience": ""}`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `author_id`
- **Occurrences:** 2
- **Context:** `"author_id": "",`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `author_name`
- **Occurrences:** 3
- **Context:** `"author_name": "",`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `author_profile_picture`
- **Occurrences:** 3
- **Context:** `"author_profile_picture": "",`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `author_url`
- **Occurrences:** 6
- **Context:** `"author_url": "",`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)


## B

### `break`
- **Occurrences:** 5
- **Context:** `break`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)


## C

### `CometFeedStoryAudienceStrategy`
- **Occurrences:** 2
- **Context:** `if isinstance(meta, dict) and meta.get("__typename") == "CometFeedStoryAudienceStrategy"`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `calculate_media_count`
- **Occurrences:** 2
- **Context:** `"media_count": calculate_media_count(fb_post_data),`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `categories`
- **Occurrences:** 1
- **Context:** `"categories": None,`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `com`
- **Occurrences:** 4
- **Context:** `"platform": "facebook.com",`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `comet_photo_attachment_resolution_renderer`
- **Occurrences:** 1
- **Context:** `resolution_renderer = media.get("comet_photo_attachment_resolution_renderer", {})`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `comet_sections`
- **Occurrences:** 16
- **Context:** `(story_node.get("comet_sections") or {}).get("context_layout", {}).get("story", {}).get("creation_ti...`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `comet_ufi_summary_and_actions_renderer`
- **Occurrences:** 1
- **Context:** `summary_renderer = feedback_target.get("comet_ufi_summary_and_actions_renderer", {})`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `cometfeedstoryaudiencestrategy`
- **Occurrences:** 2
- **Context:** `if isinstance(meta, dict) and meta.get("__typename") == "CometFeedStoryAudienceStrategy"`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `comment_count`
- **Occurrences:** 3
- **Context:** `"comment_count": 0,`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `comment_rendering`
- **Occurrences:** 3
- **Context:** `comment_rendering = feedback_target.get("comment_rendering_instance", {})`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `comment_rendering_instance`
- **Occurrences:** 1
- **Context:** `comment_rendering = feedback_target.get("comment_rendering_instance", {})`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `comments`
- **Occurrences:** 4
- **Context:** `"""Extract likes, comments, shares, and other engagement metrics"""`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `content`
- **Occurrences:** 2
- **Context:** `(story_node.get("comet_sections") or {}).get("content", {}).get("story", {}).get("wwwURL"),`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `context_layout`
- **Occurrences:** 8
- **Context:** `(story_node.get("comet_sections") or {}).get("context_layout", {}).get("story", {}).get("creation_ti...`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `context_sections`
- **Occurrences:** 3
- **Context:** `context_sections = (story_node.get("comet_sections") or {}).get("context_layout", {})`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `continue`
- **Occurrences:** 1
- **Context:** `continue`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `count`
- **Occurrences:** 8
- **Context:** `engagement_info["reaction_count"] = feedback_data["reaction_count"].get("count", 0)`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `creation_time`
- **Occurrences:** 12
- **Context:** `"creation_time": None,`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `creation_time_formatted`
- **Occurrences:** 3
- **Context:** `"creation_time_formatted": None,`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `creation_time_sources`
- **Occurrences:** 2
- **Context:** `creation_time_sources = [`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)


## D

### `Dict`
- **Occurrences:** 23
- **Context:** `from typing import Dict, Any`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `data`
- **Occurrences:** 5
- **Context:** `def parse_facebook_posts(data):`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `datetime`
- **Occurrences:** 4
- **Context:** `from datetime import datetime`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `def`
- **Occurrences:** 14
- **Context:** `def parse_facebook_posts(data):`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `description`
- **Occurrences:** 3
- **Context:** `if privacy_scope and "description" in privacy_scope:`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `dict`
- **Occurrences:** 23
- **Context:** `from typing import Dict, Any`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)


## E

### `Error`
- **Occurrences:** 3
- **Context:** `print(f"Error parsing post data: {e}")`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `Exception`
- **Occurrences:** 2
- **Context:** `except Exception as e:`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `Extract`
- **Occurrences:** 1
- **Context:** `"""Extract likes, comments, shares, and other engagement metrics"""`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `edge`
- **Occurrences:** 3
- **Context:** `for edge in top_reactions["edges"]:`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `edges`
- **Occurrences:** 3
- **Context:** `for post in data["data"]["viewer"]["news_feed"]["edges"]:`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `elif`
- **Occurrences:** 6
- **Context:** `elif entity_type == "User":`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `encoding`
- **Occurrences:** 1
- **Context:** `with open("fb_post_input.json", "r", encoding="utf-8") as f:`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `engagement`
- **Occurrences:** 1
- **Context:** `"""Extract likes, comments, shares, and other engagement metrics"""`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `engagement_bookmark_count`
- **Occurrences:** 1
- **Context:** `"engagement_bookmark_count": 0,`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `engagement_info`
- **Occurrences:** 10
- **Context:** `engagement_info = extract_engagement_data(story_node)`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `engagement_like_count`
- **Occurrences:** 1
- **Context:** `"engagement_like_count": fb_post_data.get("reaction_count", 0),`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `engagement_reply_count`
- **Occurrences:** 1
- **Context:** `"engagement_reply_count": fb_post_data.get("comment_count", 0),`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `engagement_retweet_count`
- **Occurrences:** 1
- **Context:** `"engagement_retweet_count": fb_post_data.get("share_count", 0),`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `engagement_view_count`
- **Occurrences:** 1
- **Context:** `"engagement_view_count": 0,`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `entity`
- **Occurrences:** 7
- **Context:** `entity = range_item.get("entity", {})`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `entity_type`
- **Occurrences:** 3
- **Context:** `entity_type = entity.get("__typename")`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `error`
- **Occurrences:** 3
- **Context:** `print(f"Error parsing post data: {e}")`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `except`
- **Occurrences:** 9
- **Context:** `except Exception as e:`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `exception`
- **Occurrences:** 2
- **Context:** `except Exception as e:`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `extract`
- **Occurrences:** 1
- **Context:** `"""Extract likes, comments, shares, and other engagement metrics"""`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `extract_actors_info`
- **Occurrences:** 2
- **Context:** `actors_info = extract_actors_info(story_node)`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `extract_attachments`
- **Occurrences:** 2
- **Context:** `attachments_info = extract_attachments(story_node)`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `extract_engagement_data`
- **Occurrences:** 2
- **Context:** `engagement_info = extract_engagement_data(story_node)`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `extract_handle_from_url`
- **Occurrences:** 2
- **Context:** `"user_handle": extract_handle_from_url(fb_post_data.get("author_url", "")),`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `extract_message_content`
- **Occurrences:** 2
- **Context:** `message_info = extract_message_content(story_node)`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `extract_privacy_info`
- **Occurrences:** 2
- **Context:** `privacy_info = extract_privacy_info(story_node)`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)


## F

### `Facebook`
- **Occurrences:** 5
- **Context:** `"platform": "facebook.com",`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `facebook`
- **Occurrences:** 5
- **Context:** `"platform": "facebook.com",`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `facebook_data`
- **Occurrences:** 2
- **Context:** `facebook_data = json.load(f)`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `fb_post`
- **Occurrences:** 2
- **Context:** `for fb_post in fb_posts_data:`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `fb_post_data`
- **Occurrences:** 23
- **Context:** `def normalize_facebook_post(fb_post_data):`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `fb_post_input`
- **Occurrences:** 1
- **Context:** `with open("fb_post_input.json", "r", encoding="utf-8") as f:`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `fb_posts_data`
- **Occurrences:** 2
- **Context:** `def normalize_facebook_posts_batch(fb_posts_data):`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `feedback`
- **Occurrences:** 4
- **Context:** `(story_node.get("comet_sections") or {}).get("feedback", {}).get("story", {}).get("story_ufi_contain...`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `feedback_context`
- **Occurrences:** 3
- **Context:** `feedback_context = ufi_container.get("feedback_context", {})`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `feedback_data`
- **Occurrences:** 12
- **Context:** `feedback_data = summary_renderer.get("feedback", {})`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `feedback_story`
- **Occurrences:** 3
- **Context:** `feedback_story = (story_node.get("comet_sections") or {}).get("feedback", {}).get("story", {})`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `feedback_target`
- **Occurrences:** 4
- **Context:** `feedback_target = feedback_context.get("feedback_target_with_context", {})`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `feedback_target_with_context`
- **Occurrences:** 1
- **Context:** `feedback_target = feedback_context.get("feedback_target_with_context", {})`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `float`
- **Occurrences:** 1
- **Context:** `if isinstance(creation_time, (int, float)):`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `format_media`
- **Occurrences:** 2
- **Context:** `"media": format_media(fb_post_data),`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `format_mentions`
- **Occurrences:** 2
- **Context:** `"post_mentions": format_mentions(fb_post_data.get("mentions", [])),`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `format_timestamp`
- **Occurrences:** 2
- **Context:** `"post_timestamp": format_timestamp(fb_post_data.get("creation_time")),`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `fromtimestamp`
- **Occurrences:** 2
- **Context:** `post_info["creation_time_formatted"] = datetime.fromtimestamp(source).strftime("%Y-%m-%d %H:%M:%S")`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)


## G

### `get`
- **Occurrences:** 148
- **Context:** `"post_id": story_node.get("post_id"),`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `group`
- **Occurrences:** 1
- **Context:** `return match.group(1)`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)


## H

### `Hashtag`
- **Occurrences:** 1
- **Context:** `if entity_type == "Hashtag":`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `hashtag`
- **Occurrences:** 1
- **Context:** `if entity_type == "Hashtag":`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `hashtag_text`
- **Occurrences:** 2
- **Context:** `hashtag_text = message_info["message_text"][range_item["offset"] : range_item["offset"] + range_item...`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `hashtags`
- **Occurrences:** 2
- **Context:** `message_info = {"message_text": "", "hashtags": [], "mentions": [], "links": []}`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `height`
- **Occurrences:** 4
- **Context:** `"height": (media.get("viewer_image") or {}).get("height"),`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)


## I

### `IndexError`
- **Occurrences:** 2
- **Context:** `except (KeyError, IndexError, TypeError) as e:`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `i18n_reaction_count`
- **Occurrences:** 2
- **Context:** `if "i18n_reaction_count" in feedback_data:`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `i18n_share_count`
- **Occurrences:** 2
- **Context:** `if "i18n_share_count" in feedback_data:`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `image`
- **Occurrences:** 5
- **Context:** `image = resolution_renderer.get("image", {})`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `image_uri`
- **Occurrences:** 3
- **Context:** `"image_uri": "",`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `indexerror`
- **Occurrences:** 2
- **Context:** `except (KeyError, IndexError, TypeError) as e:`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `int`
- **Occurrences:** 3
- **Context:** `engagement_info["reaction_count"] = int(feedback_data["i18n_reaction_count"])`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `is_ad`
- **Occurrences:** 1
- **Context:** `"is_ad": False,`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `is_verified`
- **Occurrences:** 1
- **Context:** `"is_verified": False,`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `isinstance`
- **Occurrences:** 12
- **Context:** `elif "reaction_count" in feedback_data and isinstance(feedback_data["reaction_count"], dict):`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `isoformat`
- **Occurrences:** 1
- **Context:** `return dt.isoformat()`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `items`
- **Occurrences:** 2
- **Context:** `media_item = {k: v for k, v in media_item.items() if v is not None}`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)


## J

### `join`
- **Occurrences:** 1
- **Context:** `return ",".join(mention_texts)`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `json`
- **Occurrences:** 3
- **Context:** `import json`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)


## K

### `KeyError`
- **Occurrences:** 6
- **Context:** `except (KeyError, IndexError, TypeError) as e:`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `keyerror`
- **Occurrences:** 6
- **Context:** `except (KeyError, IndexError, TypeError) as e:`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)


## L

### `len`
- **Occurrences:** 2
- **Context:** `count += len(fb_post_data.get("photos", []))`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `length`
- **Occurrences:** 2
- **Context:** `hashtag_text = message_info["message_text"][range_item["offset"] : range_item["offset"] + range_item...`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `likes`
- **Occurrences:** 1
- **Context:** `"""Extract likes, comments, shares, and other engagement metrics"""`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `links`
- **Occurrences:** 2
- **Context:** `message_info = {"message_text": "", "hashtags": [], "mentions": [], "links": []}`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `load`
- **Occurrences:** 1
- **Context:** `facebook_data = json.load(f)`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `localized_name`
- **Occurrences:** 1
- **Context:** `"name": reaction_node.get("localized_name"),`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)


## M

### `main_actor`
- **Occurrences:** 4
- **Context:** `main_actor = actors[0]`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `match`
- **Occurrences:** 3
- **Context:** `match = re.search(pattern, author_url)`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `media`
- **Occurrences:** 8
- **Context:** `media = (styles.get("attachment") or {}).get("media", {})`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `media_count`
- **Occurrences:** 1
- **Context:** `"media_count": calculate_media_count(fb_post_data),`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `media_item`
- **Occurrences:** 12
- **Context:** `media_item = {`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `media_items`
- **Occurrences:** 6
- **Context:** `media_items = []`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `mention`
- **Occurrences:** 8
- **Context:** `for mention in mentions:`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `mention_text`
- **Occurrences:** 2
- **Context:** `mention_text = message_info["message_text"][range_item["offset"] : range_item["offset"] + range_item...`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `mention_texts`
- **Occurrences:** 4
- **Context:** `mention_texts = []`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `mentions`
- **Occurrences:** 6
- **Context:** `message_info = {"message_text": "", "hashtags": [], "mentions": [], "links": []}`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `message`
- **Occurrences:** 3
- **Context:** `(story_node.get("message") or {}).get("text", ""),`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `message_data`
- **Occurrences:** 3
- **Context:** `message_data = story_node.get("message", {})`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `message_info`
- **Occurrences:** 9
- **Context:** `message_info = extract_message_content(story_node)`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `message_sources`
- **Occurrences:** 2
- **Context:** `message_sources = [`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `message_text`
- **Occurrences:** 5
- **Context:** `message_info = {"message_text": "", "hashtags": [], "mentions": [], "links": []}`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `meta`
- **Occurrences:** 4
- **Context:** `(meta.get("story") or {}).get("privacy_scope", {})`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `meta_item`
- **Occurrences:** 4
- **Context:** `for meta_item in metadata:`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `metadata`
- **Occurrences:** 4
- **Context:** `.get("metadata", [])`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `metrics`
- **Occurrences:** 1
- **Context:** `"""Extract likes, comments, shares, and other engagement metrics"""`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)


## N

### `name`
- **Occurrences:** 2
- **Context:** `"author_name": main_actor.get("name", ""),`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `news_feed`
- **Occurrences:** 1
- **Context:** `for post in data["data"]["viewer"]["news_feed"]["edges"]:`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `next`
- **Occurrences:** 1
- **Context:** `next(`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `node`
- **Occurrences:** 2
- **Context:** `posts.append(parse_facebook_post(post["node"]))`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `normalize_facebook_post`
- **Occurrences:** 2
- **Context:** `def normalize_facebook_post(fb_post_data):`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `normalize_facebook_posts_batch`
- **Occurrences:** 2
- **Context:** `def normalize_facebook_posts_batch(fb_posts_data):`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `normalized`
- **Occurrences:** 2
- **Context:** `normalized = {`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `normalized_post`
- **Occurrences:** 5
- **Context:** `normalized_post = normalize_facebook_post(fb_post)`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `normalized_posts`
- **Occurrences:** 3
- **Context:** `normalized_posts = []`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `normalizing`
- **Occurrences:** 1
- **Context:** `print(f"Error normalizing Facebook post: {e}")`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `not`
- **Occurrences:** 8
- **Context:** `if not privacy_info["privacy_scope"]:`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)


## O

### `offset`
- **Occurrences:** 4
- **Context:** `hashtag_text = message_info["message_text"][range_item["offset"] : range_item["offset"] + range_item...`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `open`
- **Occurrences:** 1
- **Context:** `with open("fb_post_input.json", "r", encoding="utf-8") as f:`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `other`
- **Occurrences:** 1
- **Context:** `"""Extract likes, comments, shares, and other engagement metrics"""`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)


## P

### `Photo`
- **Occurrences:** 12
- **Context:** `if "photo" in attachment.get("style_list", []):`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `page_info`
- **Occurrences:** 1
- **Context:** `"page_info": {},`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `pages`
- **Occurrences:** 1
- **Context:** `r"facebook\.com/pages/[^/]+/(\d+)",`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `parse_facebook_post`
- **Occurrences:** 2
- **Context:** `posts.append(parse_facebook_post(post["node"]))`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `parse_facebook_posts`
- **Occurrences:** 2
- **Context:** `def parse_facebook_posts(data):`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `parsed_post`
- **Occurrences:** 2
- **Context:** `parsed_post = parse_facebook_posts(facebook_data)`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `parsing`
- **Occurrences:** 2
- **Context:** `print(f"Error parsing post data: {e}")`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `pass`
- **Occurrences:** 6
- **Context:** `pass`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `pattern`
- **Occurrences:** 2
- **Context:** `for pattern in patterns:`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `patterns`
- **Occurrences:** 2
- **Context:** `patterns = [`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `photo`
- **Occurrences:** 12
- **Context:** `if "photo" in attachment.get("style_list", []):`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `photo_info`
- **Occurrences:** 3
- **Context:** `photo_info = {`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `photos`
- **Occurrences:** 6
- **Context:** `attachments_info = {"attachments": [], "photos": [], "videos": [], "links": []}`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `php`
- **Occurrences:** 1
- **Context:** `r"facebook\.com/profile\.php\?id=(\d+)",`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `platform`
- **Occurrences:** 1
- **Context:** `"platform": "facebook.com",`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `post`
- **Occurrences:** 5
- **Context:** `for post in data["data"]["viewer"]["news_feed"]["edges"]:`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `post_display_time`
- **Occurrences:** 1
- **Context:** `"post_display_time": fb_post_data.get("creation_time_formatted", ""),`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `post_id`
- **Occurrences:** 5
- **Context:** `"post_id": story_node.get("post_id"),`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `post_info`
- **Occurrences:** 10
- **Context:** `post_info = {`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `post_mentions`
- **Occurrences:** 1
- **Context:** `"post_mentions": format_mentions(fb_post_data.get("mentions", [])),`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `post_text`
- **Occurrences:** 1
- **Context:** `"post_text": fb_post_data.get("message_text", ""),`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `post_timestamp`
- **Occurrences:** 1
- **Context:** `"post_timestamp": format_timestamp(fb_post_data.get("creation_time")),`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `post_url`
- **Occurrences:** 1
- **Context:** `"post_url": fb_post_data.get("url", ""),`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `posts`
- **Occurrences:** 3
- **Context:** `posts = []`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `print`
- **Occurrences:** 4
- **Context:** `print(f"Error parsing post data: {e}")`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `privacy_info`
- **Occurrences:** 7
- **Context:** `privacy_info = extract_privacy_info(story_node)`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `privacy_scope`
- **Occurrences:** 15
- **Context:** `privacy_info = {"privacy_scope": "", "audience": ""}`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `privacy_sources`
- **Occurrences:** 2
- **Context:** `privacy_sources = [`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `profile`
- **Occurrences:** 1
- **Context:** `r"facebook\.com/profile\.php\?id=(\d+)",`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `profile_pic`
- **Occurrences:** 2
- **Context:** `profile_pic = story_actors[0].get("profile_picture", {})`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `profile_picture`
- **Occurrences:** 1
- **Context:** `profile_pic = story_actors[0].get("profile_picture", {})`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)


## R

### `range_item`
- **Occurrences:** 8
- **Context:** `for range_item in message_data["ranges"]:`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `ranges`
- **Occurrences:** 2
- **Context:** `if "ranges" in message_data:`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `reaction_count`
- **Occurrences:** 8
- **Context:** `"reaction_count": 0,`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `reaction_id`
- **Occurrences:** 1
- **Context:** `"reaction_id": reaction_node.get("id"),`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `reaction_node`
- **Occurrences:** 3
- **Context:** `reaction_node = edge.get("node", {})`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `reactions_breakdown`
- **Occurrences:** 1
- **Context:** `"reactions_breakdown": {},`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `resolution_renderer`
- **Occurrences:** 3
- **Context:** `resolution_renderer = media.get("comet_photo_attachment_resolution_renderer", {})`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)


## S

### `search`
- **Occurrences:** 1
- **Context:** `match = re.search(pattern, author_url)`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `sentiment`
- **Occurrences:** 1
- **Context:** `"sentiment": None,`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `share_count`
- **Occurrences:** 7
- **Context:** `"share_count": 0,`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `shareable_from_perspective_of_feed_ufi`
- **Occurrences:** 1
- **Context:** `.get("shareable_from_perspective_of_feed_ufi", {})`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `shares`
- **Occurrences:** 1
- **Context:** `"""Extract likes, comments, shares, and other engagement metrics"""`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `source`
- **Occurrences:** 10
- **Context:** `for source in creation_time_sources:`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `startswith`
- **Occurrences:** 2
- **Context:** `if text and not text.startswith("@"):`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `story`
- **Occurrences:** 19
- **Context:** `(story_node.get("comet_sections") or {}).get("context_layout", {}).get("story", {}).get("creation_ti...`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `story_actors`
- **Occurrences:** 3
- **Context:** `story_actors = (actor_photo.get("story") or {}).get("actors", [])`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `story_data`
- **Occurrences:** 2
- **Context:** `story_data = meta_item.get("story", {})`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `story_id`
- **Occurrences:** 1
- **Context:** `"story_id": story_node.get("id"),`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `story_node`
- **Occurrences:** 32
- **Context:** `def parse_facebook_post(story_node: Dict[str, Any]) -> Dict[str, Any]:`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `story_ufi_container`
- **Occurrences:** 3
- **Context:** `(story_node.get("comet_sections") or {}).get("feedback", {}).get("story", {}).get("story_ufi_contain...`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `str`
- **Occurrences:** 19
- **Context:** `def parse_facebook_post(story_node: Dict[str, Any]) -> Dict[str, Any]:`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `strftime`
- **Occurrences:** 1
- **Context:** `post_info["creation_time_formatted"] = datetime.fromtimestamp(source).strftime("%Y-%m-%d %H:%M:%S")`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `style`
- **Occurrences:** 2
- **Context:** `if any(style in style_list for style in ["photo", "video"]):`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `style_list`
- **Occurrences:** 10
- **Context:** `"style_list": attachment.get("style_list", []),`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `styles`
- **Occurrences:** 4
- **Context:** `styles = attachment.get("styles", {})`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `summary_renderer`
- **Occurrences:** 3
- **Context:** `summary_renderer = feedback_target.get("comet_ufi_summary_and_actions_renderer", {})`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)


## T

### `TypeError`
- **Occurrences:** 7
- **Context:** `except (KeyError, IndexError, TypeError) as e:`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `tags`
- **Occurrences:** 1
- **Context:** `"tags": None,`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `target`
- **Occurrences:** 4
- **Context:** `target = attachment.get("target", {})`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `text`
- **Occurrences:** 11
- **Context:** `(story_node.get("message") or {}).get("text", ""),`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `timestamp`
- **Occurrences:** 1
- **Context:** `(story_node.get("comet_sections") or {}).get("timestamp", {}).get("story", {}).get("creation_time"),`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `top_reactions`
- **Occurrences:** 6
- **Context:** `"top_reactions": [],`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `total_count`
- **Occurrences:** 1
- **Context:** `engagement_info["comment_count"] = comments.get("total_count", 0)`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `try`
- **Occurrences:** 9
- **Context:** `try:`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `type`
- **Occurrences:** 6
- **Context:** `"type": attachment.get("__typename", ""),`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `typeerror`
- **Occurrences:** 7
- **Context:** `except (KeyError, IndexError, TypeError) as e:`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `typing`
- **Occurrences:** 1
- **Context:** `from typing import Dict, Any`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)


## U

### `User`
- **Occurrences:** 1
- **Context:** `elif entity_type == "User":`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `ufi_container`
- **Occurrences:** 3
- **Context:** `ufi_container = (feedback_story.get("story_ufi_container") or {}).get("story", {})`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `update`
- **Occurrences:** 6
- **Context:** `post_info.update(message_info)`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `uri`
- **Occurrences:** 2
- **Context:** `actors_info["author_profile_picture"] = profile_pic.get("uri", "")`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `url`
- **Occurrences:** 17
- **Context:** `"url": None,`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `url_sources`
- **Occurrences:** 2
- **Context:** `url_sources = [`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `user`
- **Occurrences:** 1
- **Context:** `elif entity_type == "User":`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `user_display_name`
- **Occurrences:** 1
- **Context:** `"user_display_name": fb_post_data.get("author_name", ""),`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `user_handle`
- **Occurrences:** 1
- **Context:** `"user_handle": extract_handle_from_url(fb_post_data.get("author_url", "")),`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `user_profile_pic_url`
- **Occurrences:** 1
- **Context:** `"user_profile_pic_url": fb_post_data.get("author_profile_picture", ""),`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `utf`
- **Occurrences:** 1
- **Context:** `with open("fb_post_input.json", "r", encoding="utf-8") as f:`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)


## V

### `ValueError`
- **Occurrences:** 2
- **Context:** `except (KeyError, TypeError, ValueError):`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `valueerror`
- **Occurrences:** 2
- **Context:** `except (KeyError, TypeError, ValueError):`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `video`
- **Occurrences:** 8
- **Context:** `for video in videos:`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `videos`
- **Occurrences:** 5
- **Context:** `attachments_info = {"attachments": [], "photos": [], "videos": [], "links": []}`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `viewer`
- **Occurrences:** 1
- **Context:** `for post in data["data"]["viewer"]["news_feed"]["edges"]:`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `viewer_image`
- **Occurrences:** 2
- **Context:** `"width": (media.get("viewer_image") or {}).get("width"),`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)


## W

### `width`
- **Occurrences:** 4
- **Context:** `"width": (media.get("viewer_image") or {}).get("width"),`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `wwwurl`
- **Occurrences:** 2
- **Context:** `(story_node.get("comet_sections") or {}).get("content", {}).get("story", {}).get("wwwURL"),`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)


## _

### `__main__`
- **Occurrences:** 1
- **Context:** `if __name__ == "__main__":`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `__name__`
- **Occurrences:** 1
- **Context:** `if __name__ == "__main__":`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

### `__typename`
- **Occurrences:** 5
- **Context:** `entity_type = entity.get("__typename")`
- **See:** [fb_post_extractor.py docs](./fb_post_extractor_docs.md)

