def select(data):
    n = len(data)

    for i in range(n - 1):
        min_index = i

        for j in range(i + 1, n):
            if data[j] < data[min_index]:
                min_index = j

        # 最小値と先頭を交換
        data[i], data[min_index] = data[min_index], data[i]

    return data

def main():
    data = [10,20,3,1,7]

    print("並び替え前",data)
    afterData = select(data)

    print("並び替え後",afterData)

if __name__ == '__main__':
    main()

'''
初期
[10, 20, 3, 1, 7]

1周目（i=0）
未整列
[10, 20, 3, 1, 7]
最小を探す：
1 が最小
[1, 20, 3, 10, 7]
先頭が確定

2周目（i=1）
未整列
[20, 3, 10, 7]
最小：→ 3
交換：[1, 3, 20, 10, 7]

3周目（i=2）
[20, 10, 7] → 最小 7
[1, 3, 7, 10, 20]
'''

'''
未整列の範囲で最小値を探して未整列範囲の先頭に持ってくる
'''