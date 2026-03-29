class TextTracker:
    """
    Store short text snippets under one topic.

    Class variable:
        tracker_count: counts how many TextTracker objects have been created
    Instance variables:
        topic: the name of this tracker
        snippets: a list of snippet strings stored in this tracker
    """

    tracker_count = 0

    def __init__(self, topic):
        """
        Create a new TextTracker object.

        Arguments:
            topic: string, the topic name for this tracker
        """
        # TODO: complete the constructor
        # Hint:
        # 1. store the topic in an instance variable
        # 2. create an empty list for snippets
        # 3. increase TextTracker.tracker_count by 1
        pass

    def add_snippet(self, snippet):
        """
        Add one snippet string to this tracker.

        Arguments:
            snippet: string
        """
        # TODO: complete the method
        pass

    def get_total_words(self):
        """
        Return the total number of space-separated words across all snippets.
        """
        # TODO: complete the method
        total_words = 0
        return total_words

    def __len__(self):
        """
        Return the number of snippets stored in this tracker.
        """
        # TODO: complete the method
        return 0

    def __str__(self):
        """
        Return a summary string in the exact format:
        "{topic}: {len(self)} snippets, {self.get_total_words()} words"
        """
        # TODO: complete the method
        return ""

    def __add__(self, snippet):
        """
        Return a new TextTracker object with the same topic and all of the
        current snippets, plus one new snippet.

        The original object should not change.
        """
        # TODO: complete the method
        new_tracker = None
        return new_tracker


if __name__ == "__main__":
    print("*** Testing TextTracker ***")
    tracker = TextTracker("Lecture 8")
    print(tracker)

    tracker.add_snippet("python classes")
    tracker.add_snippet("special methods")
    print(len(tracker))
    print(tracker.get_total_words())
    print(tracker)

    new_tracker = tracker + "build objects"
    print(tracker)
    print(new_tracker)
    print(TextTracker.tracker_count)

    tracker.topic = "Lecture 8 Review"
    print(tracker)
