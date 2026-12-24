/* Física del muñeco de palo: partículas unidas por varillas (Verlet), músculos que tiran hacia la pose, choques con cajas, pelotas y consigo mismo. */
#include <math.h>
#define V(a,i,k) a[3*(i)+(k)]
static void golpe(double*hit,int i,double m,double nx,double ny,double nz){ if(m>hit[4*i]){hit[4*i]=m;hit[4*i+1]=nx;hit[4*i+2]=ny;hit[4*i+3]=nz;} }
void paso(int nsub,double h,int it,int N,double*x,double*p,const double*w,const double*r,const double*reb,int nc,const int*ci,const double*cl,const double*ck,const int*ct,
          int nb,const double*bx,int np,const int*par,const double*t0,const double*t1,const double*om,double zeta,double g,const double*roz,double*hit){
  for(int s=0;s<nsub;s++){
    double u=(s+1.)/nsub;
    for(int i=0;i<N;i++){ if(w[i]==0){for(int k=0;k<3;k++){double q=V(t0,i,k)+(V(t1,i,k)-V(t0,i,k))*u;V(p,i,k)=V(x,i,k);V(x,i,k)=q;}continue;}
      for(int k=0;k<3;k++){ double v=(V(x,i,k)-V(p,i,k))/h, a=(k==2?-g:0)-.35*v; if(om[i]>0){double tg=V(t0,i,k)+(V(t1,i,k)-V(t0,i,k))*u, tv=(V(t1,i,k)-V(t0,i,k))/(nsub*h); a+=om[i]*om[i]*(tg-V(x,i,k))+2*zeta*om[i]*(tv-v)+(k==2?g:0);} V(p,i,k)=V(x,i,k); V(x,i,k)+=v*h+a*h*h; } }
    for(int q=0;q<it;q++){
      for(int c=0;c<nc;c++){ int a=ci[2*c],b=ci[2*c+1]; double d[3],l=0; for(int k=0;k<3;k++){d[k]=V(x,b,k)-V(x,a,k);l+=d[k]*d[k];} l=sqrt(l)+1e-12; double e=l-cl[c]; if((ct[c]==1&&e>0)||(ct[c]==2&&e<0))continue; double ws=w[a]+w[b]; if(ws==0)continue; double f=ck[c]*e/l/ws; for(int k=0;k<3;k++){V(x,a,k)+=d[k]*f*w[a];V(x,b,k)-=d[k]*f*w[b];} }
      for(int c=0;c<np;c++){ int a=par[2*c],b=par[2*c+1]; double d[3],l=0,R=r[a]+r[b]; for(int k=0;k<3;k++){d[k]=V(x,b,k)-V(x,a,k);l+=d[k]*d[k];} if(l>=R*R)continue; l=sqrt(l)+1e-12; double ws=w[a]+w[b]; if(ws==0)continue; double e=(R-l), f=e/l/ws; for(int k=0;k<3;k++){V(x,a,k)-=d[k]*f*w[a];V(x,b,k)+=d[k]*f*w[b];} golpe(hit,a,e*w[a]/ws/h,d[0]/l,d[1]/l,d[2]/l); golpe(hit,b,e*w[b]/ws/h,-d[0]/l,-d[1]/l,-d[2]/l); }
      for(int i=0;i<N;i++){ if(w[i]==0||r[i]<=0)continue; for(int b=0;b<nb;b++){ const double*B=bx+6*b; double c[3],d[3],l=0; int in=1; for(int k=0;k<3;k++){double q2=V(x,i,k); c[k]=q2<B[k]?B[k]:q2>B[k+3]?B[k+3]:q2; if(c[k]!=q2)in=0; d[k]=q2-c[k]; l+=d[k]*d[k];}
          double n[3]={0,0,0},e; if(in){ double m=1e9;int kk=2,sg=1; for(int k=0;k<3;k++){double a1=V(x,i,k)-B[k],a2=B[k+3]-V(x,i,k); if(a1<m){m=a1;kk=k;sg=-1;} if(a2<m){m=a2;kk=k;sg=1;}} n[kk]=sg; e=m+r[i]; } else { if(l>=r[i]*r[i])continue; l=sqrt(l)+1e-12; for(int k=0;k<3;k++)n[k]=d[k]/l; e=r[i]-l; }
          double vn=0,v[3]; for(int k=0;k<3;k++){v[k]=V(x,i,k)-V(p,i,k);vn+=v[k]*n[k];} for(int k=0;k<3;k++)V(x,i,k)+=n[k]*e; if(vn<0){ golpe(hit,i,-vn/h,-n[0],-n[1],-n[2]); double vt[3],mt=0; for(int k=0;k<3;k++){vt[k]=v[k]-vn*n[k];mt+=vt[k]*vt[k];} mt=sqrt(mt)+1e-12; double fr=1-roz[i]*(-vn)/mt; if(fr<0)fr=0; double rb=(-vn/h<1.2)?0:reb[i]; for(int k=0;k<3;k++)V(p,i,k)=V(x,i,k)-(vt[k]*fr-rb*vn*n[k]); } } }
    } } }
