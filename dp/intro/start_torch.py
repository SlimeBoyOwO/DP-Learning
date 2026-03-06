import torch

# 创建一个包含0到11的连续整数的张量
x = torch.arange(12)  

# 查看张量的形状（维度大小）
x.shape  

# 查看张量中元素的总数量
x.numel()  

# 将一维张量重塑为3行4列的二维张量
X = x.reshape(3, 4)  

# 创建一个2x3x4的全0张量
torch.zeros((2, 3, 4))  
# 创建一个2x3x4的全1张量
torch.ones((2, 3, 4))  

# 创建一个3x4的张量，其元素从标准正态分布中随机采样
torch.randn(3,4)  

# 从列表直接创建一个3x4的张量
torch.tensor([[2,1,4,3],[1,2,3,4],[4,3,2,1]])

test_x = torch.tensor([1.0,2,4,8])
test_y = torch.tensor([2,2,2,2])

print("运算演示")
print(test_x + test_y)
print(test_x - test_y)
print(test_x * test_y)
print(test_x / test_y)
print(test_x ** test_y)     # 幂运算

torch.exp(x)  # 指数运算

print("拼接演示")
tensor_X = torch.arange(12, dtype=torch.float32).reshape(3, 4)
tensor_Y = torch.tensor([[2.0, 1, 4, 3], [1, 2, 3, 4], [4, 3, 2, 1]])
torch.cat((tensor_X, tensor_Y), dim=0)  # 沿着第0维拼接
torch.cat((tensor_X, tensor_Y), dim=1)  # 沿着第1维拼接
# 查看拼接
print(torch.cat((tensor_X, tensor_Y), dim=0))
print(torch.cat((tensor_X, tensor_Y), dim=1))

print("逻辑运算符演示")
print(tensor_X == tensor_Y)

print("求和演示")
print(torch.sum(tensor_X))

# 广播
print("广播演示")
a = torch.arange(3).reshape((3, 1))
b = torch.arange(2).reshape((1, 2))
print(a + b)        # a 和 b 会复制行和列

# 索引和切片
print("索引和切片演示")
tensor_X[-1]  # 索引最后一列
tensor_X[1: 3]  # 索引第1行第2列的元素

tensor_X[1,2] = 9



