
class Solution:
    def isValid(self, s: str) -> bool:

        # optimal solution 
        # Create an empty stack to store opening brackets
        stack = []

        # Dictionary: closing bracket -> opening bracket
        closeToOpen = {
            ")": "(",
            "]": "[",
            "}": "{"
        }

        # Go through each character in the string
        for c in s:

            # Check if c is a closing bracket
            if c in closeToOpen:

                # Make sure stack is not empty AND
                # the last opening bracket matches c
                if stack and stack[-1] == closeToOpen[c]:

                    # Remove the matched opening bracket
                    stack.pop()

                else:
                    # No opening bracket or wrong match
                    return False

            else:
                # c is an opening bracket, so save it
                stack.append(c)

        # An empty stack means all brackets matched
        return True if not stack else False

        