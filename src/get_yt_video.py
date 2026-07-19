from youtubesearchpython import VideosSearch
def get_yt_video_link(query, limit=3):
    video_search = VideosSearch(query=query, limit=limit)
    result = video_search.result()
    video_titles = [video['title'] for video in result.get('result', [])]
    video_links = [video['link'] for video in result.get('result', [])]
    return video_titles, video_links


# user_query = "Explain Adaptive Radiation"
# video_titles, video_links = get_yt_video_link(user_query)
# print(video_titles, video_links)