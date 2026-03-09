import torch
import torch.nn as nn

class WaveletInspiredAttention(nn.Module):
    def init(self, in_channels):
        super().init()
        # 1. 低通滤波器：用步长为1的平均池化提取低频背景，保持分辨率完全不变 (TRT 极度友好)
        self.low_pass = nn.AvgPool2d(kernel_size=3, stride=1, padding=1)

        # 2. 对应论文中的 f_fg 和 f_bg：用 1x1 卷积进行线性映射
        self.fg_conv = nn.Conv2d(in_channels, in_channels, 1)
        self.bg_conv = nn.Conv2d(in_channels, in_channels, 1)
        self.sigmoid = nn.Sigmoid()


    def forward(self, x):
        # --- 步骤 1：频域解耦 ---
        x_low = self.low_pass(x)      # 低频分量：提取大面积雾霾、模糊拖影和背景
        x_high = x - x_low            # 高频分量：原图减去低频，剩下的全是锐利的边缘和轮廓！

        # --- 步骤 2：计算前景注意力（按图索骥找边缘） ---
        a_fg = self.sigmoid(self.fg_conv(x_high))
        x_fg = a_fg * x               # 提取清晰的前景特征

        # --- 步骤 3：计算背景注意力（识别并压制模糊） ---
        a_bg = self.sigmoid(self.bg_conv(x_low))

        # --- 步骤 4：特征聚合与残差输出 ---
        # 用背景掩码进一步过滤前景，加上 x 原图(残差连接)是为了防止训练初期梯度消失
        x_out = x_fg * a_bg + x
        return x_ou
    
    #检测一下再次保存上传git
    <body>
demo
<demo>