def insertion(data):
    n = len(data)

    for i in range(1, n):
        key = data[i]      # 挿入したい値
        j = i - 1

        while j >= 0 and data[j] > key:
            data[j + 1] = data[j]  # 右にずらす
            j -= 1

        data[j + 1] = key  # 空いた場所に挿入

    return data

def main():
    data = [10,20,3,1,7]

    print("並び替え前",data)
    afterData = insertion(data)

    print("並び替え後",afterData)

if __name__ == '__main__':
    main()

'''
一番左は常に整列済みとして新しい要素を正しい位置に挿入する

初期：
[10, 20, 3, 1, 7]

① i=1（20）
[10 | 20, 3, 1, 7]
 10と比較 → OK → そのまま

② i=2（3）
[10, 20 | 3, 1, 7]
動き：
20 → 右へ
10 → 右へ
結果：
[3, 10, 20, 1, 7]

③ i=3（1）
[3, 10, 20 | 1, 7]
20 → 右
10 → 右
3 → 右
[1, 3, 10, 20, 7]
'''