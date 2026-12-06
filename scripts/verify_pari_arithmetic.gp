\\ PARI/GP Independent Arithmetic Cross-Check (`scripts/verify_pari_arithmetic.gp`)
\\ Run with: /opt/homebrew/bin/gp -q scripts/verify_pari_arithmetic.gp
\\ Verifies:
\\   P1: Section 4.4 worked example L'(1,chi)/L(1,chi) for q=3, d=23 & class number formula
\\   P2: Section 6A quadratic class numbers via qfbclassno vs analytic L(1, chi_{-d})
\\   P3: Section 6C Dirichlet L-function zeros (L(1/2, chi) != 0) & Lemma A.0_chi means
\\   P4: Lemma 2 exact height-h Honda valuation, support, and leading p-adic digit via serreverse
\\   P5: Theorem E zero-gcd, zero-exponent, zero-log resolvent & all-order cumulants (r=2,3,4) on f_DH, F_5, zeta

\p 40
pass_cnt = 0;
fail_cnt = 0;

ok(tag, cond, msg) = {
  if(cond,
    pass_cnt++; printf("[PASS] %s: %s\n", tag, msg),
    fail_cnt++; printf("[FAIL] %s: %s\n", tag, msg)
  );
};

kap_dh = (sqrt(10 - 2*sqrt(5)) - 2) / (sqrt(5) - 1);
c_dh_fn(n) = my(r = n % 5); if(r == 0, 0, if(r == 1, 1, if(r == 2, kap_dh, if(r == 3, -kap_dh, -1))));
c_f5_fn(n) = (2 + kronecker(5, n) + if(n % 5 == 0, 2*sqrt(5), 0)) / 3;
chi1_fn(n) = my(r = n % 5); if(r == 0, 0, if(r == 1, 1, if(r == 2, I, if(r == 3, -I, -1))));
d_dh(p) = conj(chi1_fn(p)) - chi1_fn(p);
c0_f5(n) = 1 + if(n % 5 == 0, sqrt(5), 0);
d_f5(p) = kronecker(5, p) - c0_f5(p);

comp_lam_omega(cfn, N) = {
  my(L = vector(N), A = vector(N));
  for(n = 2, N,
    my(s = cfn(n) * bigomega(n));
    fordiv(n, d, if(d < n && d >= 2, s -= cfn(n/d) * L[d]));
    L[n] = s;
    A[n] = s / bigomega(n);
  );
  return([L, A]);
};

conv_vec(f, g, N) = {
  my(h = vector(N));
  for(n = 1, N,
    my(s = 0);
    fordiv(n, d, s += f[d] * g[n/d]);
    h[n] = s;
  );
  return(h);
};

inv_vec(f, N) = {
  my(g = vector(N));
  g[1] = 1;
  for(n = 2, N,
    my(s = 0);
    fordiv(n, d, if(d > 1, s -= f[d] * g[n/d]));
    g[n] = s;
  );
  return(g);
};

{
\\ ---- P1: Section 4.4 worked example L'(1,chi)/L(1,chi) ----
L3 = lfuncreate(-3);
L23 = lfuncreate(-23);
c3 = real(lfun(L3, 1, 1) / lfun(L3, 1));
c23 = real(lfun(L23, 1, 1) / lfun(L23, 1));
ok("P1a", abs(c3 - 0.368282) < 1e-6, Str("c_{chi_3} = ", precision(c3, 12)));
ok("P1b", abs(c23 - (-0.422120948038)) < 1e-11, Str("c_{chi_23} = ", precision(c23, 15)));

\\ ---- P2: Section 6A class numbers qfbclassno vs analytic L(1, chi_{-d}) ----
discs = [-3, -4, -7, -8, -11, -23, -47, -71, -419];
p2_ok = 1;
for(i = 1, #discs,
  d = discs[i];
  w = if(d == -3, 6, if(d == -4, 4, 2));
  h_alg = qfbclassno(d);
  Ld = lfuncreate(d);
  h_ana = real(lfun(Ld, 1)) * w * sqrt(-d) / (2 * Pi);
  if(abs(h_alg - h_ana) > 1e-25, p2_ok = 0);
);
ok("P2", p2_ok && qfbclassno(-23) == 3 && qfbclassno(-47) == 5 && qfbclassno(-419) == 9,
   "qfbclassno matches analytic L(1, chi_{-d}) to < 1e-25 across all 9 discriminants");

\\ ---- P3: Section 6C Dirichlet L-function zeros & Lemma A.0_chi ----
L4 = lfuncreate(-4);
z4 = lfunzeros(L4, 15);
z3 = lfunzeros(L3, 15);
ok("P3a", #z4 >= 1 && abs(lfun(L4, 1/2)) > 0.4 && #z3 >= 1 && abs(lfun(L3, 1/2)) > 0.4,
   Str("L(1/2, chi_{-4}) and L(1/2, chi_{-3}) nonzero; first ordinates ", precision(z4[1], 8), ", ", precision(z3[1], 8)));

N_p = 80;
L4i = lfuninit(L4, [1/2, 0, 1200]);
L3i = lfuninit(L3, [1/2, 0, 1500]);
A_gen = sum(n = N_p, 2*N_p - 1, lfun(L4i, 1/2 + I*(7*n + 1))) / N_p;
al3 = 2*Pi/log(2);
A_res = sum(n = N_p, 2*N_p - 1, lfun(L3i, 1/2 + I*(al3*n + 1))) / N_p;
L_res = 1 / (1 - kronecker(-3, 2) * 2^(-1/2 - I));
ok("P3b", abs(A_gen - 1) < 0.25 && abs(A_res - L_res) < 0.25 && abs(A_res - 1) > 0.3,
   Str("Lemma A.0_chi at N=80: |A_gen - 1| = ", precision(abs(A_gen-1), 4), ", |A_res - L_res| = ", precision(abs(A_res-L_res), 4)));

\\ ---- P4: Lemma 2 exact height-h Honda valuation & leading p-adic digit via serreverse ----
cases = [[2,1,6], [2,2,6], [2,3,4], [3,1,6], [3,2,4], [5,1,5], [5,2,3], [7,1,4]];
p4_ok = 1;
for(ci = 1, #cases,
  p = cases[ci][1]; h = cases[ci][2]; mmax = cases[ci][3];
  q = p^h - 1;
  deg_max = 1 + mmax * q;
  lh = O(X^(deg_max + 1));
  j = 0;
  while(p^(h*j) <= deg_max,
    lh += X^(p^(h*j)) / p^j;
    j++;
  );
  Uh = serreverse(lh);
  for(a = 1, deg_max,
    ua = polcoef(Uh, a);
    ca = a! * ua;
    if((a - 1) % q != 0,
      if(ca != 0, p4_ok = 0),
      m = (a - 1) \ q;
      want_v = m * (p^h - p) \ (p - 1);
      if(ca == 0 || valuation(ca, p) != want_v,
        p4_ok = 0,
        unit = (ca / p^want_v) % p;
        want_u = if(p == 2, 1, ((-1)^(m*(h+1))) % p);
        if(unit != want_u, p4_ok = 0);
      );
    );
  );
);
ok("P4", p4_ok, "Lemma 2 support, exact valuation, and leading p-adic digit (-1)^{m(h+1)} mod p verified via serreverse");

q31 = 3^1 - 1;
lh31 = X + X^3 / 3 + O(X^5);
U31 = serreverse(lh31);
c_test = (1 + q31)! * polcoef(U31, 1 + q31);
v_test = (3^1 - 3) \ 2;
u_test = (c_test / 3^v_test) % 3;
ok("P4_twin", Mod(u_test, 3) != Mod(-1, 3), Str("twin: h-free (-1)^m refuted at (p=3,h=1,m=1): got ", u_test, " mod 3"));

\\ ---- P5: Theorem E(a)-(b) Zero-gcd, zero-exponent, zero-log resolvent & all-order cumulants (r=2,3,4) ----
LA_dh = comp_lam_omega(c_dh_fn, 550); L_dh = LA_dh[1]; A_dh = LA_dh[2];
LA_f5 = comp_lam_omega(c_f5_fn, 220); L_f5 = LA_f5[1]; A_f5 = LA_f5[2];
LA_ze = comp_lam_omega(n -> 1, 220);  L_ze = LA_ze[1]; A_ze = LA_ze[2];

\\ Direct convolution resolvent check on F_5 (zero log, zero exp)
c0_vec = vector(220, n, c0_f5(n));
c1_vec = vector(220, n, kronecker(5, n));
W_f5 = conv_vec(inv_vec(c0_vec, 220), vector(220, n, c1_vec[n] - c0_vec[n]), 220);
d1_lamW = vector(220, n, if(n == 1, 1, (1/3) * W_f5[n]));
dOm_W = vector(220, n, bigomega(n) * W_f5[n]);
rhs_res = conv_vec(inv_vec(d1_lamW, 220), (1/3) * dOm_W, 220);
LA_f5_0 = comp_lam_omega(c0_f5, 220); L_f5_0 = LA_f5_0[1];
err_res = 0;
for(n = 2, 220,
  my(d = abs((L_f5[n] - L_f5_0[n]) - rhs_res[n]));
  if(d > err_res, err_res = d);
);

lam_dh = (1 + I * kap_dh) / 2;
k2_dh = lam_dh * (1 - lam_dh);
k3_dh = lam_dh * (1 - lam_dh) * (1 - 2 * lam_dh);
k4_dh = lam_dh * (1 - lam_dh) * (1 - 6 * lam_dh + 6 * lam_dh^2);
err_dh = max(abs(A_dh[6] - k2_dh*d_dh(2)*d_dh(3)),
         max(abs(A_dh[10] - k2_dh*d_dh(2)*d_dh(5)),
         max(abs(A_dh[14] - k2_dh*d_dh(2)*d_dh(7)),
         max(abs(A_dh[30] - k3_dh*d_dh(2)*d_dh(3)*d_dh(5)),
         max(abs(A_dh[42] - k3_dh*d_dh(2)*d_dh(3)*d_dh(7)),
             abs(A_dh[546] - k4_dh*d_dh(2)*d_dh(3)*d_dh(7)*d_dh(13)))))));

lam_f5 = 1/3;
k2_f5 = lam_f5 * (1 - lam_f5);
k3_f5 = lam_f5 * (1 - lam_f5) * (1 - 2 * lam_f5);
k4_f5 = lam_f5 * (1 - lam_f5) * (1 - 6 * lam_f5 + 6 * lam_f5^2);
err_f5 = max(abs(A_f5[6] - k2_f5*d_f5(2)*d_f5(3)),
         max(abs(A_f5[10] - k2_f5*d_f5(2)*d_f5(5)),
         max(abs(A_f5[30] - k3_f5*d_f5(2)*d_f5(3)*d_f5(5)),
         max(abs(A_f5[42] - k3_f5*d_f5(2)*d_f5(3)*d_f5(7)),
             abs(A_f5[210] - k4_f5*d_f5(2)*d_f5(3)*d_f5(5)*d_f5(7))))));

err_ze = 0;
for(n = 2, 220, if(omega(n) >= 2, if(abs(L_ze[n]) > err_ze, err_ze = abs(L_ze[n]))));

ok("P5", err_res < 1e-30 && err_dh < 1e-30 && err_f5 < 1e-30 && err_ze < 1e-30 && abs(A_dh[42]*log(42) - (-2.294963)) < 1e-5 && abs(A_dh[546]*log(546) - (-16.920534)) < 1e-5 && abs(A_f5[210]*log(210) - (-10.253987)) < 1e-5,
   Str("Theorem E zero-log resolvent & cumulants (r=2,3,4) < 1e-30: Lambda_DH(42)=", precision(A_dh[42]*log(42), 6), ", Lambda_F5(210)=", precision(A_f5[210]*log(210), 6)));

printf("%d of %d PARI/GP checks pass\n", pass_cnt, pass_cnt + fail_cnt);
if(fail_cnt > 0, quit(1));
quit(0);
}
