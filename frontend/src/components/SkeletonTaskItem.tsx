export default function SkeletonTaskItem() {
  return (
    <div className="rounded-lg p-5 bg-muted border border-border shadow animate-pulse">
      <div className="flex items-start justify-between">
        <div className="flex items-start space-x-4 flex-1">
          <div className="flex-shrink-0 w-6 h-6 rounded-lg border-2 border-muted-foreground/20 bg-muted-foreground/10"></div>
          <div className="flex-1 space-y-2">
            <div className="h-5 bg-muted-foreground/20 rounded w-3/4"></div>
            <div className="h-4 bg-muted-foreground/20 rounded w-full"></div>
            <div className="h-4 bg-muted-foreground/20 rounded w-2/3"></div>
          </div>
        </div>
        <div className="flex items-center space-x-2">
          <div className="h-4 w-16 bg-muted-foreground/20 rounded"></div>
          <div className="h-8 w-8 bg-muted-foreground/20 rounded-lg"></div>
          <div className="h-8 w-8 bg-muted-foreground/20 rounded-lg"></div>
        </div>
      </div>
    </div>
  );
}