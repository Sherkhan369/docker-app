import dynamic from 'next/dynamic';
import { Suspense } from 'react';

// Dynamically import the LoginPageWrapper component with suspense
const LoginPageWrapper = dynamic(() => import('@/components/LoginPageWrapper'), {
  loading: () => (
    <div className="min-h-screen flex items-center justify-center bg-background p-4">
      <div className="w-full max-w-md">
        <div className="bg-card rounded-lg shadow-lg p-8 border border-border">
          <div className="text-center">
            <div className="animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-primary mx-auto mb-4"></div>
            <p className="text-muted-foreground">Loading login form...</p>
          </div>
        </div>
      </div>
    </div>
  ),
});

export default function LoginPage() {
  return (
    <Suspense fallback={
      <div className="min-h-screen flex items-center justify-center bg-background p-4">
        <div className="w-full max-w-md">
          <div className="bg-card rounded-lg shadow-lg p-8 border border-border">
            <div className="text-center">
              <div className="animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-primary mx-auto mb-4"></div>
              <p className="text-muted-foreground">Loading login form...</p>
            </div>
          </div>
        </div>
      </div>
    }>
      <LoginPageWrapper />
    </Suspense>
  );
}