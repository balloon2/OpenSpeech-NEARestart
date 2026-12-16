import re
import os

class StemFormatter():
    def __init__(self):
        self.symbols={
            "plus or minus": r"\pm",
            "natural log": r"\ln",
            "multiplied by": r"\times",
            "divided by": r"\div",
            "is equal to": "=",
            "to the power": "^",
            "plus": "+",
            "minus": "-",
            "times": r"\times",
            "equals": "=",
            "over": "/",
            "squared": "^2",
            "cubed": "^3",
            "sine": r"\sin",
            "cosine": r"\cos",
            "tangent": r"\tan",
            "logarithm": r"\log",
            "log": r"\log",
            "alpha": r"\alpha",
            "beta": r"\beta",
            "gamma": r"\gamma",
            "delta": r"\delta",
            "theta": r"\theta",
            "lambda": r"\lambda",
            "pi": r"\pi",
            "sigma": r"\sigma",
            "omega": r"\omega",
        }
    def convertToLatex(self,text):
        output=str(text)
        output=output.lower().strip()
        
        #StructuralPatternConversion
        output= re.sub(

        )
        #Derivatives
        output=re.sub(

        )
        #Handles squre root and parenthised integers/variables etc
        output=re.sub(

        )
        #handles exponents
        output=re.sub(

        )
        #fractions
        output=re.sub(

        )

        for i,u in self.symbols.items():
            pattern=r"\b"+re.escape(i)+r"\b"
            output=re.sub(pattern,lambda:u,output)
        output=re.sub(r"\s*\^\s*","^",output)
        output=re.sub(r"(\\(?:sin|cos|tan|log|ln))\s+",r"\1",output)
        output=output.strip()
        return output
    def export(self, text, dir):
        os.makedirs(dir)
        