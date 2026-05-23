import React from 'react';
import { cn } from '@/lib/utils';

interface SectionHeadingProps {
  title: string;
  subtitle?: string;
  className?: string;
  alignment?: 'left' | 'center' | 'right';
  action?: React.ReactNode;
}

const SectionHeading: React.FC<SectionHeadingProps> = ({
  title,
  subtitle,
  className,
  alignment = 'left',
  action,
}) => {
  const alignmentClasses = {
    left: 'text-left',
    center: 'text-center',
    right: 'text-right',
  };

  return (
    <div className={cn('mb-8', className)}>
      <div className={cn('flex items-end justify-between', {
        'flex-col items-center': alignment === 'center',
        'flex-col items-start': alignment === 'left',
        'flex-col items-end': alignment === 'right',
      })}>
        <div className={alignmentClasses[alignment]}>
          <h2 className="text-2xl md:text-3xl font-bold tracking-tight">{title}</h2>
          
          {subtitle && (
            <p className="mt-2 text-muted-foreground">{subtitle}</p>
          )}
        </div>
        
        {action && <div className="mt-4">{action}</div>}
      </div>
    </div>
  );
};

export default SectionHeading;
