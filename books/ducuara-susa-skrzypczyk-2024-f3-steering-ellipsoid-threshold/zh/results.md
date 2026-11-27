# 精确结论与证明

设 $\rho$ 为复数域上的 $4\times4$ 正半定、迹为一的矩阵，$a,b$ 为 Alice、Bob 的 Bloch 向量，$T_{ij}=\operatorname{tr}(\rho\,\sigma_i\otimes\sigma_j)$，$E=\|T\|_F^2$。当 $|a|<1$，$c_B=|(b-T^{\mathsf T}a)/(1-|a|^2)|$；当 $|a|=1$，状态为乘积态且 $c_B=|b|$。互换双方定义 $c_A$。$B$ 表示优化的 CHSH 分数除以二；$f$ 表示与最大纠缠纯态的最大重叠。$H_A,HB_A$ 分别表示所有可逆 Alice 滤波后 $F_3,B$ 的上确界；交换双方定义 $H_B,HB_B$。

::: {.theorem #f3-threshold title="三设置导引的精确门槛" mathesis="collected:ducuara-susa-skrzypczyk-2024-f3-steering-ellipsoid-threshold:3:s1" lean="D5/S3/Quantum/Contextuality/SteeringEllipsoidFThreeThreshold.result"}
每个双量子比特态满足 $F_3\le\max\{\sqrt{3(1-c_B)},1\}$。对于每个实数 $0\le t<2/3$，存在 $c_B=t$ 且 $F_3>1$ 的状态。因此恰好 $[0,2/3)$ 中的中心长度可以出现违背。
:::

**证明路线。** 将 $T^{\mathsf T}T$ 的迹平均分到 Bob 的正交三轴上，得到 $F_3^2=E$。写 $\Delta_B(X)=\operatorname{tr}(X^2)-\operatorname{tr}((\operatorname{tr}_A X)^2)$。用 $G=(2\rho_A)^{-1/2}$ 白化 Alice；其逆变换将 $\Delta_B$ 乘以 $1-|a|^2$（每个 Alice 块的行列式按 $|\det G|^2$ 缩放）。白化后 Bob 的向量长度为 $c_B$，故 [@canonical-bounds] 给出 $\Delta_B(\rho)\le(1-|a|^2)(1/2-c_B)$；纯边缘的乘积态两端均为零。三个坐标方向的自旋翻转重叠非负，求和即得 $2E+|a|^2\le3+6\Delta_B(\rho)$，于是应用前章的直线论证。

具体见证为 $D=2-2t-t^2$、$s=t(1-t)/D$、$p=\sqrt{(1-t)(1-s^2)}$、$q=1-t+ts$，取

$$
\rho_{t,s}=\frac12\begin{pmatrix}1+s&0&0&p\\0&0&0&0\\0&0&t(1-s)&0\\p&0&0&(1-t)(1-s)\end{pmatrix}.
$$

因 $D>0$ 且 $D-t(1-t)=2-3t>0$，有 $0\le s<1$。非对角所在的二阶块为秩一正矩阵，其余对角元非负；迹为一。$a=se_3$、$b=(t+(1-t)s)e_3$、$T=\operatorname{diag}(p,-p,q)$，代入得 $c_B=t$。展开得到 $D(2p^2+q^2-1)=(2-3t)^2$，故严格违背。

::: {.remark #canonical-bounds title="均匀边缘下的谱界与纯度界" mathesis="collected:ducuara-susa-skrzypczyk-2024-f3-steering-ellipsoid-threshold:3:s2"}
（原文引理 2；两个分句分别有 Lean 依据。）

若密度矩阵 $\eta$ 满足 $\eta_A=I/2$，且 Bob 的 Bloch 向量长度为 $c$，则 $\eta\le(1-c/2)I_4$ 且 $\Delta_B(\eta)\le1/2-c$。
:::

::: {.proof #pf-canonical-bounds}
取一个本征分量 $\lambda|\psi\rangle\langle\psi|$。纯态的两边缘 Bloch 向量长度相同，记为 $r$。去掉该分量后，余项迹为 $1-\lambda$；Alice 的均匀边缘要求余项抵消长度 $\lambda r$，故 $\lambda r\le1-\lambda$。Bob 的三角不等式于是给 $c\le\lambda r+1-\lambda\le2(1-\lambda)$。令 $L=1-c/2\ge1/2$。若最大本征值 $x\le1/2$，平方和至多 $1/2$；否则至多 $x^2+(1-x)^2\le L^2+(1-L)^2$。减去 Bob 的纯度 $(1+c^2)/2$ 即得第二式。
:::

::: {.remark #companions title="精确的伴随界" mathesis="collected:ducuara-susa-skrzypczyk-2024-f3-steering-ellipsoid-threshold:3:s3"}
（原文推论 3。）

对每个双量子比特态，$B\le\max\{\sqrt{2(1-c_B)},1\}$，且 $f\le1-c_B/2$。对每个 $c_B\in[0,1]$，第一界是精确上确界，第二界可达到。论文第 4 节分别使用同一纯度估计控制两个方向的平方相关量，以及通过独立的见证态实现最优性。冻结库中两条伴随定理分别使用 Alice 的中心，CHSH 另需将分数除以二；交换双方得到这里的两条结论，但并没有一个逐字对应的合取声明。
:::

::: {.corollary #filter-thresholds title="单侧滤波的导引与 CHSH 排除门槛" mathesis="collected:ducuara-susa-skrzypczyk-2024-f3-steering-ellipsoid-threshold:3:s4" status="written-proof" proof="pf-filter-thresholds" doi="10.5281/zenodo.24406592" source="Corollary 4" request="https://github.com/the-omega-institute/trureturing-requests/issues/598"}
若 $c_B\ge2/3$，则 $H_A\le1$；若 $c_A\ge2/3$，则 $H_B\le1$。若 $c_B\ge1/2$，则 $HB_A\le1$；若 $c_A\ge1/2$，则 $HB_B\le1$。所有等号边界均包含在内。
:::

::: {.proof #pf-filter-thresholds}
Alice 筛选后效应 $M$ 对应筛选前效应射线 $K^\dagger MK$；可逆性使正效应射线一一对应。缩放不改变归一化条件态，所以 $c_B$ 不变。将 [@f3-threshold] 和 [@companions] 应用于轨道中的每个状态，再取上确界。交换双方，$T$ 转置，不改变 $F_3$ 或 $B$。
:::

::: {.lemma #filter-energy title="单侧滤波后的三设置分数恒等式" mathesis="collected:ducuara-susa-skrzypczyk-2024-f3-steering-ellipsoid-threshold:3:s5" status="written-proof" proof="pf-filter-energy" doi="10.5281/zenodo.24406592" source="Lemma 5" request="https://github.com/the-omega-institute/trureturing-requests/issues/599"}
对 Alice 的滤波 $K$，设其效应正比于 $I+u\cdot\sigma$ 且 $|u|<1$。归一化后的状态满足

$$F_3(\rho_K)^2=\frac{(1-|u|^2)(E-|b|^2)+|b+T^{\mathsf T}u|^2}{(1+a\cdot u)^2}.$$
:::

::: {.proof #pf-filter-energy}
归一化因子为 $d=1+a\cdot u>0$。Bob 的新向量为 $(b+T^{\mathsf T}u)/d$。Alice 边缘的行列式和 $\Delta_B$ 的块行列式恒等式同乘 $(1-|u|^2)/d^2$，故 $1-|a_K|^2$ 和 $\Delta_B(\rho_K)$ 同按此比例变化。将它们代入 $E_K=4\Delta_B(\rho_K)+1-|a_K|^2+|b_K|^2$ 即得。
:::

::: {.corollary #singlet-optimum title="单重态与乘积态混合的滤波最优值" mathesis="collected:ducuara-susa-skrzypczyk-2024-f3-steering-ellipsoid-threshold:3:s6" status="written-proof" proof="pf-singlet-optimum" doi="10.5281/zenodo.24406592" source="Corollary 6" request="https://github.com/the-omega-institute/trureturing-requests/issues/600"}
设 $0\le p\le1$，$\omega_p=p|\Psi^-\rangle\langle\Psi^-|+(1-p)|00\rangle\langle00|$，$\Psi^-=(|01\rangle-|10\rangle)/\sqrt2$。若 $p\le1/2$，$H_A=H_B=1$；若 $p>1/2$，两者均为 $\sqrt{1+2(2p-1)^2/(-3p^2+6p-2)}$。对每个 $p>0$，双侧 $F_3$、$B$ 的筛选上确界分别是 $\sqrt3,\sqrt2$。因此 $0<p\le1/2$ 有最大但局部双侧分别不可达的隐藏 $F_3$ 违背。单侧 CHSH 违背恰在 $p>2/3$；未筛选的 $F_3$ 和 $B$ 违背分别恰在 $p>2/3$ 与 $p>1/\sqrt2$。
:::

::: {.proof #pf-singlet-optimum}
两中心均为 $2(1-p)/(2-p)$，故 [@filter-thresholds] 排除 $p\le1/2$ 的单侧 $F_3$ 违背。Alice 取 $\operatorname{diag}(\sqrt x,1)$，增量 $F_3^2-1$ 为 $8px((2p-1)-(1-p)x)/(p+(2-p)x)^2$；当 $p>0$ 且 $x\downarrow0$ 时趋于零。对于 $p>1/2$，任意效应的横向分量在 [@filter-energy] 分子的平方系数 $2p(1-2p)$ 为负、分母不变，故只需对角效应。对 $x>0$，用配方（或求导）得最大点 $x=p(2p-1)/(-4p^2+7p-2)$。$p=0$ 是纯乘积态。交换双方得到 Bob 的式子。

同一对角筛选产生两个横向奇异值 $k=2p\sqrt x/(p+(2-p)x)$ 和一个纵向相关量 $\ell=((2-3p)x-p)/(p+(2-p)x)$。若 $p>2/3$，小的 $x>0$ 使 $k^2+\ell^2>1$；反向由中心界得出。双侧施加 $\operatorname{diag}(\varepsilon,1)$ 将 $p$ 变为 $p/[p+(1-p)\varepsilon^2]$，随 $\varepsilon\downarrow0$ 趋于一；单重态达到两分数的量子上限。未筛选时，$F_3^2=1-4p+6p^2$，$B^2=\max\{2p^2,p^2+(1-2p)^2\}$，解严格不等式即可。
:::

以下设 $0<\theta\le\pi/4$、$z=\cos2\theta$，$\phi_\theta=\cos\theta|00\rangle+\sin\theta|11\rangle$，其边缘为 $\rho_A,\rho_B$。隐藏违背的分型只针对上述测试与筛选，不是关于任意测量的结论。

::: {.corollary #asymmetric-optima title="非对称含噪 Schmidt 态的单侧最优值" mathesis="collected:ducuara-susa-skrzypczyk-2024-f3-steering-ellipsoid-threshold:3:s7" status="written-proof" proof="pf-asymmetric-optima" doi="10.5281/zenodo.24406592" source="Corollary 7" request="https://github.com/the-omega-institute/trureturing-requests/issues/601"}
令 $\mu=p|\phi_\theta\rangle\langle\phi_\theta|+(1-p)\rho_A\otimes I/2$，$0\le p\le1$。则 $c_B=0$、$c_A=z(1-p^2)/(1-p^2z^2)$、$H_A=\sqrt3p$、$HB_A=\sqrt2p$。若 $p>1/\sqrt3$ 且 $c_A\ge2/3$，则 $F_3$ 的隐藏违背可由 Alice 取得而不能由 Bob 取得；固定 $1/\sqrt3<p<1$，足够小的正 $\theta$ 满足条件。CHSH 的对应条件为 $p>1/\sqrt2$ 且 $c_A\ge1/2$；固定 $1/\sqrt2<p<1$ 时也非空。
:::

::: {.proof #pf-asymmetric-optima}
由 $a=ze_3$、$b=pze_3$、$T=\operatorname{diag}(p\sin2\theta,-p\sin2\theta,p)$ 求中心。Alice 的对角滤波 $\operatorname{diag}(1/\cos\theta,1/\sin\theta)$ 给出 Bell 态与白噪声混合的各向同性态；可逆性保持整个 Alice 优化轨道。轨道上，效应 $u$ 给 $F_3^2=p^2(3-2|u|^2)$。沿 $u$ 定轴，三个奇异值为 $p,p\sqrt{1-|u|^2},p\sqrt{1-|u|^2}$，故 $B^2=p^2(2-|u|^2)$；两者均在 $u=0$ 最大。Bob 由中心界排除；对 $p<1$，$\theta\downarrow0$ 时 $c_A\to1$。
:::

::: {.corollary #symmetric-region title="对称含噪 Schmidt 态的双侧隐藏违背" mathesis="collected:ducuara-susa-skrzypczyk-2024-f3-steering-ellipsoid-threshold:3:s8" status="written-proof" proof="pf-symmetric-region" doi="10.5281/zenodo.24406592" source="Corollary 8" request="https://github.com/the-omega-institute/trureturing-requests/issues/602"}
令 $\nu=p|\phi_\theta\rangle\langle\phi_\theta|+(1-p)\rho_A\otimes\rho_B$，$0\le p\le1$。两中心均为 $z(1-p)$。设 $v=\cos\theta\sin\theta$，$J=(1-p)v^2$，$C=pv$，$H=v\sqrt{p+(1-p)^2v^2}$。若 $z(1-p)\ge2/3$ 且 $C^2>2HJ$，则存在双侧才可取得的隐藏 $F_3$ 违背。对 $0<p<1/3$，足够小的正 $\theta$ 满足条件；例如 $p=1/4,z=99/100$。CHSH 的充分条件为 $z(1-p)\ge1/2$ 且 $C^2>4HJ$；每个 $0<p<1/2$ 都有满足条件的足够小正 $\theta$。
:::

::: {.proof #pf-symmetric-region}
由 Bloch 公式得中心，单侧由 [@filter-thresholds] 排除。设原矩阵首末对角为 $A,D$，则 $H=\sqrt{AD}$，中间两对角为 $J$，首末相干项为 $C$。两方同用对角滤波 $\operatorname{diag}((D/A)^{1/4},1)$，归一化后对角为 $(H,J,J,H)/[2(H+J)]$，相干项为 $C/[2(H+J)]$。于是相关量为 $C/(H+J),-C/(H+J),(H-J)/(H+J)$。$F_3^2-1$ 为 $2(C^2-2HJ)/(H+J)^2$，$B^2-1$ 至少为 $(C^2-4HJ)/(H+J)^2$。在所给 $p$ 区间，$z(1-p)$ 趋于 $1-p$，而将严格条件除以 $v^2$ 后右侧趋于零，左侧为 $p^2>0$。显式例中 $v^2=199/40000$；平方比较验证 $C^2>2HJ$，中心为 $297/400$。
:::

这些是 [第 3 版论文](https://doi.org/10.5281/zenodo.24406592) 的结论，不把有限算例当作一般证明。单侧排除是充分条件；对称例族没有在此完全分类。
