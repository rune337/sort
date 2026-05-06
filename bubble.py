def bubble(data):
    n = len(data)

    for i in range(n - 1):
        for j in range(1, n - i):
            if data[j - 1] > data[j]:
                tmp = data[j - 1]
                data[j - 1] = data[j]
                data[j] = tmp
    return data

def main():
    data = [10,20,3,1,7]

    print("並び替え前",data)
    afterData = bubble(data)

    print("並び替え後",afterData)

if __name__ == '__main__':
    main()
    

'''
初期
[10, 20, 3, 1, 7]

10と20 → OK
20と3  → 交換 → [10, 3, 20, 1, 7]
20と1  → 交換 → [10, 3, 1, 20, 7]
20と7  → 交換 → [10, 3, 1, 7, 20]

2回目（i = 1）
[10, 3, 1, 7, 20]
10と3 → 交換 → [3, 10, 1, 7, 20]
10と1 → 交換 → [3, 1, 10, 7, 20]
10と7 → 交換 → [3, 1, 7, 10, 20]

1周ごとに「最大値」が右に押し出される
だから n - i にして範囲を狭めてる

隣同士の比較のためj-1 と jを比較
[ a , b ] → a > b なら交換
これを横にスライド
'''

'''
range は 「連続した整数を順番に生成するための仕組み」。
主に for ループで回数制御に使う。

range(終了)
range(開始, 終了)
range(開始, 終了, ステップ)
'''
