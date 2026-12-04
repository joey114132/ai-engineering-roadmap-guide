# terminal reader: the optional math fold shows its title as bold text and drops the closing tag, never inside code.
from aie import reader


def test_fold_becomes_bold_title_and_close_tag_is_dropped():
    out = reader.split_blocks("a\n<details><summary>The math (optional)</summary>\n\nx = 1\n\n</details>\nb")
    assert out == [("md", "a\n**The math (optional)**\n\nx = 1\n\nb")]


def test_fold_tags_inside_code_are_kept():
    body = "```html\n<details><summary>S</summary>\n</details>\n```"
    assert reader.split_blocks(body) == [("md", body)]


def test_gif_clip_line_becomes_a_figure():
    parts = reader.split_blocks("[![A clip](../assets/clip.gif)](../assets/clip.mp4)\n\n*Caption.*\n")
    assert parts == [("img", "A clip", "../assets/clip.gif", "Caption.")]
