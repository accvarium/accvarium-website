/* =========================================================
   Accvarium YouTube education content
   ---------------------------------------------------------
   This is the ONLY file you need to edit to add the channel
   link and new videos. They appear automatically on the Home
   page (latest 3) and the Products page (all videos), in all
   three languages.

   1. Paste your channel link into channelUrl, for example:
        channelUrl: "https://www.youtube.com/@YourChannel",

   2. Add a video by copying the example below into the videos
      list (newest first). "id" is the part after "v=" in the
      YouTube link: https://www.youtube.com/watch?v=THIS_PART

      {
        id: "VIDEO_ID",
        title: {
          en: "English title",
          tr: "Türkçe başlık",
          fa: "عنوان فارسی"
        },
        description: {
          en: "Short English description.",
          tr: "Kısa Türkçe açıklama.",
          fa: "توضیح کوتاه فارسی."
        }
        // Optional: thumbnail: "../assets/videos/my-thumbnail.jpg"
        // (otherwise YouTube's own thumbnail is used)
      },

   If a translation is missing, the English text is shown.
   ========================================================= */
window.ACCVARIUM_YOUTUBE = {
  channelUrl: "",
  videos: [
  ]
};
