import pandas as pd
import matplotlib.pyplot as plt

print("pandas", pd.__version__)
pd.Series([3, 5, 2], index=["a", "b", "c"]).plot(kind="bar", title="Todo funciona")
plt.show()