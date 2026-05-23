import React, { useEffect, useRef } from 'react';
import { Link } from 'react-router-dom';
import { useQuery } from '@tanstack/react-query';
import { productService } from '@/services/productService';
import ProductCard from '@/components/products/ProductCard';
import ProductSkeleton from '@/components/products/ProductSkeleton';
import SectionHeading from '@/components/ui/section-heading';
import { Button } from '@/components/ui/button';
import { Sparkles } from 'lucide-react';

import {
  Carousel,
  CarouselContent,
  CarouselItem,
  CarouselNext,
  CarouselPrevious
} from "@/components/ui/carousel";

import type { Product } from '@/components/products/ProductCard';

const TopAIPicks = () => {
  const { data: products = [], isLoading } = useQuery<Product[]>({
    queryKey: ['ai-recommendations'],
    queryFn: productService.getAiRecommendations
  });

  const apiRef = useRef<{ scrollNext: () => void } | null>(null);

  useEffect(() => {
    let interval: number | undefined;

    const timer = setTimeout(() => {
      if (!isLoading && products.length && apiRef.current) {
        interval = window.setInterval(() => {
          apiRef.current?.scrollNext();
        }, 2000); // every 4s
      }
    },1000);

    return () => {
      clearTimeout(timer);
      if (interval) clearInterval(interval);
    };
  }, [isLoading, products]);

  return (
    <section id="top-ai-picks" className="section-padding bg-white">
      <div className="container-custom">
        <SectionHeading 
          title="Top AI Picks for You"
          subtitle="Suggested by our AI model based on your preferences"
          alignment="left"
          action={
            <Button variant="ghost" size="sm" asChild>
              <Link to="/recommendations">
                View All <Sparkles className="ml-1 h-4 w-4" />
              </Link>
            </Button>
          }
        />

        {isLoading ? (
          <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-6 gap-4 md:gap-6">
            {[...Array(6)].map((_, idx) => (
              <ProductSkeleton key={idx} />
            ))}
          </div>
        ) : (
          <Carousel
            className="w-full"
            setApi={(api) => {
              apiRef.current = api;
            }}
            opts={{
              align: 'start',
              loop: true,
            }}
          >
            <CarouselContent className="-ml-2 md:-ml-4">
              {products.map((product, index) => (
                <CarouselItem
                  key={product.product_url || index}
                  className="pl-2 md:pl-4 basis-full sm:basis-1/2 md:basis-1/3 lg:basis-1/6 animate-carousel"
                >
                  <ProductCard product={product} index={index} />
                </CarouselItem>
              ))}
            </CarouselContent>

            <div className="hidden md:block">
              <CarouselPrevious className="left-1" />
              <CarouselNext className="right-1" />
            </div>
          </Carousel>
        )}
      </div>
    </section>
  );
};

export default TopAIPicks;
