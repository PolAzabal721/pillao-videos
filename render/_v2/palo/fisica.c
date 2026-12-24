/* Física del muñeco de palo: partículas unidas por varillas (Verlet), músculos que tiran hacia la pose, choques con cajas, pelotas y consigo mismo. */
#include <math.h>
#define V(a,i,k) a[3*(i)+(k)]
static void golpe(double*hit,int i,double m,double nx,double ny,double nz){ if(m>hit[4*i]){hit[4*i]=m;hit[4*i+1]=nx;hit[4*i+2]=ny;hit[4*i+3]=nz;} }
void paso(int nsub,double h,int it,int N,double*x,double*p,const double*w,const double*r,const double*reb,int nc,const int*ci,const double*cl,const double*ck,const int*ct,
          int nb,const double*bx,int np,const int*par,const double*t0,const double*t1,const double*om,double zeta,double g,const double*roz,const double*bl,const double*kb,double zr,double*hit){
  for(int s=0;s<nsub;s++){
    double u=(s+1.)/nsub;
    for(int i=0;i<N;i++){ if(w[i]==0){for(int k=0;k<3;k++){double q=V(t0,i,k)+(V(t1,i,k)-V(t0,i,k))*u;V(p,i,k)=V(x,i,k);V(x,i,k)=q;}continue;}
      for(int k=0;k<3;k++){ double v=(V(x,i,k)-V(p,i,k))/h, a=(k==2?-g:0)-.35*v; if(om[i]>0){double tg=V(t0,i,k)+(V(t1,i,k)-V(t0,i,k))*u, tv=(V(t1,i,k)-V(t0,i,k))/(nsub*h); a+=om[i]*om[i]*(tg-V(x,i,k))+2*zeta*om[i]*(tv-v)+(k==2?g:0);} V(p,i,k)=V(x,i,k); V(x,i,k)+=v*h+a*h*h; } }
    for(int q=0;q<it;q++){
      for(int c=0;c<nc;c++){ int a=ci[2*c],b=ci[2*c+1]; double d[3],l=0; for(int k=0;k<3;k++){d[k]=V(x,b,k)-V(x,a,k);l+=d[k]*d[k];} l=sqrt(l)+1e-12; double e=l-cl[c]; if((ct[c]==1&&e>0)||(ct[c]==2&&e<0))continue; double ws=w[a]+w[b]; if(ws==0)continue; double f=ck[c]*e/l/ws; for(int k=0;k<3;k++){V(x,a,k)+=d[k]*f*w[a];V(x,b,k)-=d[k]*f*w[b];} }
      for(int c=0;c<np;c++){ int a=par[2*c],b=par[2*c+1]; double d[3],l=0,R=r[a]+r[b]; for(int k=0;k<3;k++){d[k]=V(x,b,k)-V(x,a,k);l+=d[k]*d[k];} if(l>=R*R)continue; l=sqrt(l)+1e-12; double ws=w[a]+w[b]; if(ws==0)continue; double e=(R-l), S=bl[a]+bl[b], m1=e*w[a]/ws/h, m2=e*w[b]/ws/h; if(S>0){ double ec=e>S?e-S:0, K=(bl[a]*kb[a]+bl[b]*kb[b])/S; double u2=e/S; m1=9*u2; m2=9*u2; if(q==0){ double vr=0; for(int k=0;k<3;k++)vr+=((V(x,b,k)-V(p,b,k))-(V(x,a,k)-V(p,a,k)))*d[k]/l; for(int k=0;k<3;k++){V(p,a,k)-=.006*vr*d[k]/l*w[a]/ws;V(p,b,k)+=.006*vr*d[k]/l*w[b]/ws;} } e=ec+K*(e-ec); }
        double f=e/l/ws; for(int k=0;k<3;k++){V(x,a,k)-=d[k]*f*w[a];V(x,b,k)+=d[k]*f*w[b];} golpe(hit,a,m1,d[0]/l,d[1]/l,d[2]/l); golpe(hit,b,m2,-d[0]/l,-d[1]/l,-d[2]/l); }
      for(int i=0;i<N;i++){ if(w[i]==0||r[i]<=0)continue; for(int b=0;b<nb;b++){ const double*B=bx+6*b; double c[3],d[3],l=0; int in=1; for(int k=0;k<3;k++){double q2=V(x,i,k); c[k]=q2<B[k]?B[k]:q2>B[k+3]?B[k+3]:q2; if(c[k]!=q2)in=0; d[k]=q2-c[k]; l+=d[k]*d[k];}
          double n[3]={0,0,0},e; if(in){ double m=1e9;int kk=2,sg=1; for(int k=0;k<3;k++){double a1=V(x,i,k)-B[k],a2=B[k+3]-V(x,i,k); if(a1<m){m=a1;kk=k;sg=-1;} if(a2<m){m=a2;kk=k;sg=1;}} n[kk]=sg; e=m+r[i]; } else { if(l>=r[i]*r[i])continue; l=sqrt(l)+1e-12; for(int k=0;k<3;k++)n[k]=d[k]/l; e=r[i]-l; }
          if(bl[i]>0){ double ec=e>bl[i]?e-bl[i]:0, co=ec+kb[i]*(e-ec), v[3],vn=0,mt=0; for(int k=0;k<3;k++){v[k]=V(x,i,k)-V(p,i,k);vn+=v[k]*n[k];} golpe(hit,i,9*e/bl[i],-n[0],-n[1],-n[2]); for(int k=0;k<3;k++){v[k]-=vn*n[k];mt+=v[k]*v[k];} mt=sqrt(mt)+1e-12; double fr=roz[i]*co/mt; if(fr>1)fr=1; for(int k=0;k<3;k++){V(x,i,k)+=n[k]*co; V(p,i,k)+=v[k]*fr+(q==0?.006*vn*n[k]:0);} continue; }
          double vn=0,v[3]; for(int k=0;k<3;k++){v[k]=V(x,i,k)-V(p,i,k);vn+=v[k]*n[k];} for(int k=0;k<3;k++)V(x,i,k)+=n[k]*e; if(vn<0){ golpe(hit,i,-vn/h,-n[0],-n[1],-n[2]); double vt[3],mt=0; for(int k=0;k<3;k++){vt[k]=v[k]-vn*n[k];mt+=vt[k]*vt[k];} mt=sqrt(mt)+1e-12; double fr=1-roz[i]*(-vn)/mt; if(fr<0)fr=0; double rb=(-vn/h<1.2)?0:reb[i]; for(int k=0;k<3;k++)V(p,i,k)=V(x,i,k)-(vt[k]*fr-rb*vn*n[k]); } } }
    }
    if(zr>0) for(int c=0;c<nc;c++) if(ct[c]==0&&ck[c]<.5){ int a=ci[2*c],b=ci[2*c+1]; double d[3],l=0,vr=0,ws=w[a]+w[b]; if(ws==0)continue; for(int k=0;k<3;k++){d[k]=V(x,b,k)-V(x,a,k);l+=d[k]*d[k];} l=sqrt(l)+1e-12; for(int k=0;k<3;k++)vr+=((V(x,b,k)-V(p,b,k))-(V(x,a,k)-V(p,a,k)))*d[k]/l; for(int k=0;k<3;k++){V(p,a,k)-=zr*vr*d[k]/l*w[a]/ws;V(p,b,k)+=zr*vr*d[k]/l*w[b]/ws;} }
  } }

/* Gelatina: malla cerrada que quiere volver a su forma, tiembla, conserva el volumen y se hunde contra cajas y esferas. Un paso de fotograma. */
void gel(int nsub,double h,int nv,double*x,double*p,const double*re,int nt,const int*tr,int na,const int*ad,const double*c0,const double*c1,const double*R0,const double*R1,int nb,const double*bx,int ns,const double*s0,const double*s1,const double*sr,double wg,double ze,double wl,double kp,double V0,double*no){
  for(int s=0;s<nsub;s++){ double u=(s+1.)/nsub,C[3],Q[9],Vv=0; for(int k=0;k<3;k++)C[k]=c0[k]+(c1[k]-c0[k])*u; for(int k=0;k<9;k++)Q[k]=R0[k]+(R1[k]-R0[k])*u; double cv[3]; for(int k=0;k<3;k++)cv[k]=(c1[k]-c0[k])/(nsub*h);
    for(int i=0;i<3*nv;i++)no[i]=0;
    for(int t=0;t<nt;t++){ const int*q=tr+3*t; double a[3],b[3],n[3]; for(int k=0;k<3;k++){a[k]=V(x,q[1],k)-V(x,q[0],k);b[k]=V(x,q[2],k)-V(x,q[0],k);} n[0]=a[1]*b[2]-a[2]*b[1];n[1]=a[2]*b[0]-a[0]*b[2];n[2]=a[0]*b[1]-a[1]*b[0]; for(int k=0;k<3;k++)Vv+=(V(x,q[0],k)-C[k])*n[k]/6; for(int j=0;j<3;j++)for(int k=0;k<3;k++)V(no,q[j],k)+=n[k]; }
    double pr=kp*(1-Vv/V0); static double d[3*4096],xx[3*4096];
    for(int i=0;i<nv;i++)for(int k=0;k<3;k++)V(d,i,k)=V(x,i,k)-(C[k]+Q[3*k]*V(re,i,0)+Q[3*k+1]*V(re,i,1)+Q[3*k+2]*V(re,i,2));
    for(int i=0;i<nv;i++){ double nl=sqrt(V(no,i,0)*V(no,i,0)+V(no,i,1)*V(no,i,1)+V(no,i,2)*V(no,i,2))+1e-12; for(int k=0;k<3;k++){ double L=0;int c=0; for(int j=0;j<na;j++){int q=ad[na*i+j]; if(q<0)break; L+=V(d,q,k);c++;} L=L/c-V(d,i,k); double v=(V(x,i,k)-V(p,i,k))/h; double a=-wg*wg*V(d,i,k)-2*ze*wg*(v-cv[k])+wl*wl*L+pr*V(no,i,k)/nl; V(xx,i,k)=V(x,i,k)+v*h+a*h*h; } }
    for(int i=0;i<nv;i++){ for(int k=0;k<3;k++){V(p,i,k)=V(x,i,k);V(x,i,k)=V(xx,i,k);}
      for(int j=0;j<ns;j++){ double e[3],l=0; for(int k=0;k<3;k++){double c=s0[3*j+k]+(s1[3*j+k]-s0[3*j+k])*u; e[k]=V(x,i,k)-c; l+=e[k]*e[k];} if(l<sr[j]*sr[j]&&l>1e-9){ l=sqrt(l); for(int k=0;k<3;k++){double m=e[k]/l*(sr[j]-l); V(x,i,k)+=m; V(p,i,k)+=m*.9;} } }
      for(int b=0;b<nb;b++){ const double*B=bx+6*b; int in=1; for(int k=0;k<3;k++)if(V(x,i,k)<=B[k]||V(x,i,k)>=B[k+3])in=0; if(!in)continue; double m=1e9;int kk=2,sg=1; for(int k=0;k<3;k++){double a1=V(x,i,k)-B[k],a2=B[k+3]-V(x,i,k); if(k!=2&&a1<m&&C[k]<B[k]){m=a1;kk=k;sg=-1;} if(a2<m&&C[k]>B[k+3]-.25){m=a2;kk=k;sg=1;}} if(m>1e8)continue; V(x,i,kk)+=sg*m; V(p,i,kk)+=sg*m*.9; } }
  } }
