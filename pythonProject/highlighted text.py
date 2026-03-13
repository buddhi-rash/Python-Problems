import string



def designerPdfViewer(h, word):
    # Write your code here
    alph = list(string.ascii_lowercase)
    heights = {alph[i]: h[i] for i in range(26)}

    max_h = 0
    for let in word:
        max_h = max(max_h, heights[let])

    return max_h * len(word)


