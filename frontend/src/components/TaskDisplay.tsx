import React from 'react';
import { Card, CardContent, CardFooter, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Checkbox } from "@/components/ui/checkbox";
import { Button } from "@/components/ui/button";
import { Trash2, Edit3 } from 'lucide-react';

interface Task {
  id: string;
  title: string;
  description?: string;
  isComplete: boolean;
  createdAt: Date;
  updatedAt: Date;
  dueDate?: Date;
  priority?: 'low' | 'medium' | 'high';
}

interface TaskDisplayProps {
  task: Task;
  onToggleComplete?: (taskId: string, completed: boolean) => void;
  onDelete?: (taskId: string) => void;
  onEdit?: (taskId: string) => void;
}

interface TaskDisplayOwnProps {
  userId?: string;
}

export default function TaskDisplay({
  task,
  onToggleComplete,
  onDelete,
  onEdit,
  userId
}: TaskDisplayProps & TaskDisplayOwnProps) {
  const handleToggleComplete = () => {
    onToggleComplete?.(task.id, !task.isComplete);
  };

  const handleDelete = () => {
    onDelete?.(task.id);
  };

  const handleEdit = () => {
    onEdit?.(task.id);
  };

  const formatDate = (date?: Date) => {
    if (!date) return '';
    return new Date(date).toLocaleDateString();
  };

  return (
    <Card className={`transition-all ${task.isComplete ? 'opacity-70' : ''}`}>
      <CardHeader className="pb-2">
        <div className="flex items-start justify-between">
          <CardTitle className="text-base flex items-center gap-2">
            <Checkbox
              checked={task.isComplete}
              onCheckedChange={handleToggleComplete}
              className="mt-0.5"
            />
            <span className={task.isComplete ? 'line-through' : ''}>{task.title}</span>
          </CardTitle>
          <div className="flex gap-1">
            {onEdit && (
              <Button
                variant="ghost"
                size="sm"
                onClick={handleEdit}
                aria-label="Edit task"
              >
                <Edit3 className="h-4 w-4" />
              </Button>
            )}
            {onDelete && (
              <Button
                variant="ghost"
                size="sm"
                onClick={handleDelete}
                aria-label="Delete task"
              >
                <Trash2 className="h-4 w-4" />
              </Button>
            )}
          </div>
        </div>
      </CardHeader>

      <CardContent className="pb-2">
        {task.description && (
          <p className="text-sm text-muted-foreground">{task.description}</p>
        )}

        <div className="flex flex-wrap gap-2 mt-2">
          {task.priority && (
            <Badge variant={task.priority === 'high' ? 'destructive' : task.priority === 'medium' ? 'default' : 'secondary'}>
              {task.priority.charAt(0).toUpperCase() + task.priority.slice(1)}
            </Badge>
          )}

          {task.dueDate && (
            <Badge variant="outline">
              Due: {formatDate(task.dueDate)}
            </Badge>
          )}

          {task.isComplete && (
            <Badge variant="success">Completed</Badge>
          )}
        </div>
      </CardContent>

      <CardFooter className="flex justify-between text-xs text-muted-foreground pt-2">
        <span>Created: {formatDate(task.createdAt)}</span>
        <span>Updated: {formatDate(task.updatedAt)}</span>
      </CardFooter>
    </Card>
  );
}