dic={"bob":23,"charlie":36,"waseem":72,"salim":15,"Mid":9}
sorted_data=sorted(dic.items(),key=lambda x:x[1])
print("Dictionary in Ascending order:",sorted_data)
sorted_data=sorted(dic.items(),key=lambda x:x[1],reverse=True)
print("Dictionary in Descending order:",sorted_data)
